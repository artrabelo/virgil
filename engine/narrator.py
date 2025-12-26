from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
from dotenv import load_dotenv
from os import getenv
import logging

logging.basicConfig(level=logging.ERROR)

# Inicializa as variáveis
load_dotenv()

class AINarrator:
    def __init__(
        self,
        token=getenv("HF_TOKEN"),
        model_name: str = "pierreguillou/gpt2-small-portuguese",
        device: int | str | None = None,
        seed: int | None = 42
    ):

        self.tokenizer = AutoTokenizer.from_pretrained(model_name, use_fast=True)
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        self.pipe = pipeline(
            "text-generation",
            model=self.model,
            tokenizer=self.tokenizer,
            device=device
        )

        self.gen_kwargs = dict(
            do_sample=True,
            temperature=0.9,
            top_p=0.92,
            repetition_penalty=1.1,
            max_new_tokens=120,
            return_full_text=False,
            pad_token_id=self.tokenizer.pad_token_id,
            eos_token_id=self.tokenizer.eos_token_id,
        )

        if seed is not None:
            try:
                import torch
                torch.manual_seed(seed)
            except Exception:
                pass

    @staticmethod
    def _sanitize_prompt(prompt: str) -> str:
        if not isinstance(prompt, str):
            prompt = str(prompt)
        prompt = prompt.strip()
        return prompt if prompt else "Descreva o cenário de forma breve e imersiva."

    def narrate(self, prompt: str, **overrides) -> str:
        """
        Gera narração com parâmetros robustos e fallback.
        """
        p = self._sanitize_prompt(prompt)
        kwargs = {**self.gen_kwargs, **overrides}

        # Garante pelo menos 1 sequência
        if kwargs.get("num_return_sequences", 1) < 1:
            kwargs["num_return_sequences"] = 1

        try:
            out = self.pipe(p, **kwargs)
            text = out[0]["generated_text"].strip()
            return text or "O ambiente parece silencioso, carregado de expectativa."
        except Exception as e:
            # Fallback 1: tentar novamente com parâmetros mais conservadores
            try:
                safe = dict(self.gen_kwargs, do_sample=False, temperature=None, top_p=None)
                safe.update(overrides)
                out = self.pipe(p, **safe)
                text = out[0]["generated_text"].strip()
                if text:
                    return text
            except Exception:
                pass

            # Fallback 2: trocar de modelo rapidamente (gpt2 inglês, pequeno)
            try:
                alt_name = "gpt2"
                alt_tok = AutoTokenizer.from_pretrained(alt_name, use_fast=True)
                if alt_tok.pad_token is None:
                    alt_tok.pad_token = alt_tok.eos_token
                alt_model = AutoModelForCausalLM.from_pretrained(alt_name)
                alt_pipe = pipeline("text-generation", model=alt_model, tokenizer=alt_tok, device=self.pipe.device)

                out = alt_pipe(p, **self.gen_kwargs)
                text = out[0]["generated_text"].strip()
                if text:
                    return text
            except Exception:
                pass

            # Fallback final: mensagem estática + log curto
            return f"[Narrator] Erro ao gerar narrativa ({type(e).__name__}): {e}\n" \
                   f"Uma corrente de ar frio percorre o lugar; você sente que algo o observa nas sombras."

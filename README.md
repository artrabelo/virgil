# Virgil

Uma engine para criação de jogos no estilo texto-aventura, inspirada em RPGs interativos como *Vampiro: A Máscara*.

## Como usar

- Clone o repositório
- Crie um novo jogo com `python -m engine.run new (nome do projeto)`.

## 📂 Estrutura

```
engine/
├─ console.py
├─ core.py
├─ database.py
├─ event.py
├─ file_handler.py
├─ inventory.py
├─ player.py
├─ status_effects.py
└─ style.py

projects/
├─ (seus projetos serão criados aqui)
└─ projeto/
   ├─ config.json
   ├─ README.md
   └─ data
      ├─ items.json
      ├─ player.json
      ├─ stats.json
      └─ maps
         └─ (coloque seus mapas aqui)
```

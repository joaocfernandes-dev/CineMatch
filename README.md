
# CineMatch 🎬

Sistema inteligente de recomendação de filmes desenvolvido em Python, utilizando o dataset MovieLens Latest Small, FastAPI e Docker.

## 1. Sobre o projeto

O CineMatch é uma API de recomendação de filmes que utiliza técnicas de aprendizado de máquina para identificar filmes semelhantes e gerar recomendações personalizadas com base nas avaliações dos usuários.

O projeto foi desenvolvido como atividade acadêmica de Desenvolvimento de um Sistema de Recomendação.

## 2. Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- HTTPX
- Docker
- Docker Compose

## 3. Conjunto de dados

Foi utilizado o MovieLens Latest Small, disponibilizado pelo GroupLens Research.

O dataset contém:
- 9.742 filmes
- 100.836 avaliações
- 610 usuários
- 3.683 tags

Arquivos utilizados:
- movies.csv
- ratings.csv
- tags.csv
- links.csv

## 4. Modelo de recomendação

O CineMatch utiliza filtragem baseada em conteúdo.

Os gêneros dos filmes são transformados em representações numéricas utilizando MultiLabelBinarizer.

Em seguida, é calculada a similaridade de cosseno (Cosine Similarity), permitindo identificar filmes com características semelhantes.

Para recomendações personalizadas, o sistema considera as avaliações anteriores do usuário:
- Avaliações acima de 3 recebem peso positivo.
- Avaliações abaixo de 3 recebem peso negativo.
- Filmes já avaliados são excluídos das recomendações.

## 5. Funcionalidades da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | / | Página inicial |
| POST | /users | Cadastro de usuários |
| POST | /movies | Cadastro de filmes |
| PUT | /users/{user_id}/preferences | Atualização de preferências |
| GET | /recommendations/{user_id} | Recomendações personalizadas |
| GET | /movies/{movie_id}/similar | Filmes semelhantes |

## 6. Estrutura do projeto

CineMatch/
- app/
  - __init__.py
  - main.py
  - models.py
  - recommender.py
- data/
  - movies.csv
  - ratings.csv
  - tags.csv
  - links.csv
- tests/
  - test_api.py
- requirements.txt
- Dockerfile
- docker-compose.yml
- .dockerignore
- README.md

## 7. Instalação e execução local

Clone o repositório:

    git clone URL_DO_REPOSITORIO

Entre na pasta:

    cd CineMatch

Crie o ambiente virtual:

    py -m venv .venv

Ative o ambiente:

    .venv\Scripts\Activate.ps1

Instale as dependências:

    pip install -r requirements.txt

Execute a aplicação:

    python -m uvicorn app.main:app --reload

Acesse a documentação:

    http://127.0.0.1:8000/docs

## 8. Execução com Docker

Para construir e iniciar o container:

    docker compose up --build -d

Para verificar os containers:

    docker ps

Para encerrar:

    docker compose down

A API estará disponível em:

    http://localhost:8000/docs

## 9. Testes automatizados

Os testes foram desenvolvidos utilizando Pytest e FastAPI TestClient.

Para executar:

    python -m pytest tests/test_api.py -v

Foram implementados seis testes:
- Página inicial.
- Cadastro de usuários.
- Cadastro de filmes.
- Recomendações personalizadas.
- Busca por filmes semelhantes.
- Atualização de preferências.

Resultado obtido durante o desenvolvimento: 6 testes aprovados.

## 10. Limitações atuais

Os usuários, filmes cadastrados e avaliações adicionadas pela API são mantidos em memória durante a execução.

Os dados originais do MovieLens são carregados dos arquivos CSV. Cadastros e alterações feitos pela API não possuem persistência em banco de dados.

## 11. Conclusão

O CineMatch demonstra a aplicação prática de técnicas de sistemas de recomendação, processamento de dados, desenvolvimento de APIs e containerização.

A solução integra um algoritmo de recomendação baseado em conteúdo a uma API REST documentada com FastAPI e preparada para execução em Docker.

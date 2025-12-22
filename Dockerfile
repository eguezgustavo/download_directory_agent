FROM python:3.12-slim-bullseye as base

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

RUN curl -sSL https://install.python-poetry.org | python3 -
ENV PATH="/root/.local/bin:${PATH}"

WORKDIR /app

COPY pyproject.toml poetry.lock /app/

FROM base AS prod
RUN poetry config virtualenvs.create false \
    && poetry install --no-root --no-interaction --no-ansi

COPY . /app

CMD ["poetry", "run", "python", "main.py"]

FROM base AS dev

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    git \
    zsh \
    openssh-client \
    ca-certificates && \
    rm -rf /var/lib/apt/lists/*

RUN ZSH=/root/.oh-my-zsh \
    RUNZSH=no \
    CHSH=no \
    KEEP_ZSHRC=yes \
    sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"

SHELL ["/bin/zsh", "-c"]

RUN poetry config virtualenvs.create false \
    && poetry install --no-root --with dev --no-interaction --no-ansi

CMD ["poetry", "run", "zsh"]

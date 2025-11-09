#FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim
FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

# 環境変数でPythonバージョンを固定
ENV UV_PYTHON=python3.13

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# 依存関係のインストール
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project

# ソースコードをコピー
COPY . /app

# プロジェクトをインストール
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked

# ポートを公開
EXPOSE 5080

# uv runでFlaskを起動
CMD ["uv", "run", "flask", "--app", "main", "run", "--host=0.0.0.0", "--port=5080"]

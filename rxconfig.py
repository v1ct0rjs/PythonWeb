# rxconfig.py  (root of project)
import os, reflex as rx

BACKEND = "http://localhost:8000"            # ↔ running `reflex run --backend-only`
# BACKEND = "https://api.v1ct0r.dev"        # ← use this in prod

config = rx.Config(
    app_name="PythonWeb",
    api_url=BACKEND,                         # <── ❶ MUST NOT be empty
    cors_allowed_origins=[
        "https://www.v1ct0r.dev",
        "https://victorjs-web.vercel.app",
        "http://localhost:3000",
    ],
    frontend_port=3000,
    show_built_with_reflex=False,            # Ocultar el distintivo "Built with Reflex"
    frontend_packages=[                      # <── ❷ lock rc-util forever
        "rc-util@5.40.1",
    ],
    plugins=[
        rx.plugins.RadixThemesPlugin(
            theme=rx.theme(appearance="dark", accent_color="teal", gray_color="slate", radius="large"),
        ),
        rx.plugins.SitemapPlugin(),
    ],
    tailwind=None,  # Desactivar Tailwind como se recomienda
)

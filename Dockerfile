FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DISPLAY=:99 \
    PIP_REQUIRE_HASHES=0

WORKDIR /app

# System deps + Chrome deps + Xvfb + VNC + Qt/xcb runtime libs
RUN apt-get update && apt-get install -y \
    wget gnupg unzip xvfb x11vnc fluxbox procps \
    libnss3 libxss1 libasound2 libgbm1 libgtk-3-0 \
    libx11-xcb1 libxcomposite1 libxcursor1 libxdamage1 libxi6 \
    libxtst6 libxrandr2 libatk1.0-0 libatk-bridge2.0-0 libcups2 \
    libdrm2 libxkbcommon0 fonts-liberation ca-certificates \
    libxcb-cursor0 libxkbcommon-x11-0 libxcb-icccm4 libxcb-image0 \
    libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-xinerama0 \
    && rm -rf /var/lib/apt/lists/*

# Install Google Chrome
RUN wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | gpg --dearmor -o /usr/share/keyrings/google.gpg && \
    echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google.gpg] http://dl.google.com/linux/chrome/deb/ stable main" > /etc/apt/sources.list.d/google.list && \
    apt-get update && apt-get install -y google-chrome-stable && \
    rm -rf /var/lib/apt/lists/*

# Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# App files
COPY . .

# Startup script (idempotent, avoids Xvfb lock loop)
RUN printf '#!/bin/bash\nset -e\n\nexport DISPLAY=:99\n\nif [ -f /tmp/.X99-lock ] && ! pgrep -x Xvfb >/dev/null; then\n  rm -f /tmp/.X99-lock\nfi\n\nif ! pgrep -x Xvfb >/dev/null; then\n  Xvfb :99 -screen 0 1280x720x24 &\nfi\n\nif ! pgrep -x fluxbox >/dev/null; then\n  fluxbox >/dev/null 2>&1 &\nfi\n\nif ! pgrep -x x11vnc >/dev/null; then\n  x11vnc -display :99 -nopw -forever -shared -rfbport 5900 >/dev/null 2>&1 &\nfi\n\nexec python main.py\n' > /app/start.sh && chmod +x /app/start.sh

EXPOSE 5900
CMD ["/app/start.sh"]
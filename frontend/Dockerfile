# Build: compila el bundle estático de React/Vite.
FROM node:20-alpine AS build
WORKDIR /app

COPY package*.json ./
# --legacy-peer-deps: openapi-typescript declara peer "typescript@^5.x",
# el proyecto usa typescript@6.x (ver Fase 4).
RUN npm ci --legacy-peer-deps

COPY . .

# El fetch corre en el navegador del usuario, no en la red interna de
# Docker: tiene que apuntar a un puerto publicado en el host.
ARG VITE_API_BASE_URL=http://localhost:8000
ENV VITE_API_BASE_URL=$VITE_API_BASE_URL
RUN npm run build

# Serve: nginx sirviendo el estático generado (una sola página, sin
# client-side routing, no hace falta config de nginx custom).
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80

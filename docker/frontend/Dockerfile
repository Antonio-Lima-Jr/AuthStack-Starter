FROM node:22-alpine

WORKDIR /app/frontend

COPY frontend/package*.json ./
RUN npm ci

COPY frontend/angular.json ./
COPY frontend/tsconfig*.json ./
COPY frontend/src ./src
COPY frontend/public ./public

EXPOSE 4200

CMD ["npm", "run", "start:host"]

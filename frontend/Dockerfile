FROM node:18-alpine

WORKDIR /app

# Install dependencies
COPY package*.json ./
RUN npm install

# Copy application files
COPY . .

# Expose the port docker-compose is expecting
EXPOSE 80

# Run Vite development server on port 80
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "80"]

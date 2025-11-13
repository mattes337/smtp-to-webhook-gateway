# SMTP to Webhook Gateway

This project implements a simple SMTP server that listens for incoming emails and forwards them as a JSON payload to a pre-configured webhook URL.

## Features

-   Lightweight and simple SMTP server.
-   No SMTP authentication required.
-   Forwards emails to a webhook in JSON format.
-   Supports Basic Authentication or a custom Authorization header for the webhook.
-   Configuration via environment variables.
-   Containerized with Docker for easy deployment.

## Configuration

The server is configured using environment variables. You can create a `.env` file in the root of the project to store your configuration. An example file `.env.example` is provided.

| Variable          | Description                                                                                              | Default |
| ----------------- | -------------------------------------------------------------------------------------------------------- | ------- |
| `WEBHOOK_URL`     | **Required.** The URL of the webhook to post the email data to.                                          | `null`  |
| `SMTP_PORT`       | The port for the SMTP server to listen on.                                                               | `25`    |
| `BASIC_AUTH_USER` | The username for Basic Authentication for the webhook.                                                   | `null`  |
| `BASIC_AUTH_PASS` | The password for Basic Authentication for the webhook.                                                   | `null`  |
| `AUTH_HEADER`     | A custom `Authorization` header value to send to the webhook. If set, this will override Basic Auth.     | `null`  |

## Getting Started

### Prerequisites

-   Docker
-   Docker Compose (optional)

### Building the Docker Image

To build the Docker image, run the following command in the root directory of the project:

```bash
docker build -t smtp-webhook .
```

### Running the Container

#### Using `docker run`

Create a `.env` file with your configuration, then run the container:

```bash
docker run --env-file ./.env -p 25:25 --name smtp-webhook smtp-webhook
```

To run the container in detached mode, add the `-d` flag:

```bash
docker run -d --env-file ./.env -p 25:25 --name smtp-webhook smtp-webhook
```

#### Using `docker-compose`

Create a `.env` file. The `docker-compose.yml` file is configured to automatically load it.

To start the container with Docker Compose, run:

```bash
docker-compose up
```

To run in detached mode:

```bash
docker-compose up -d
```

To stop the container:

```bash
docker-compose down
```

## Testing

A PowerShell script is provided to send a test email to the SMTP gateway.

### Prerequisites

-   PowerShell

### Usage

To send a test email, run the following command in your terminal:

```powershell
./scripts/send-test-email.ps1 -SmtpServer <your_server_ip> -Port <your_smtp_port>
```

Replace `<your_server_ip>` with the IP address of the server running the SMTP gateway (e.g., `localhost`) and `<your_smtp_port>` with the port the SMTP server is listening on (default is `25`).

## Webhook Payload

The webhook will receive a POST request with a JSON payload containing the following fields:

-   `from`: The sender's email address.
-   `to`: The recipient's email address.
-   `subject`: The subject of the email.
-   `body`: The body of the email (plain text part).
-   `raw`: The raw email content.

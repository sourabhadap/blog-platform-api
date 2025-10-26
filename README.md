# Blog Platform API

Build a simple RESTful API that exposes standard CRUD (Create, Read, Update, Delete) operations for a personal blogging platform.

## Goals

- Understand REST conventions, best practices, and common HTTP verbs (GET, POST, PUT, PATCH, DELETE).
- Learn to model CRUD workflows with clear status codes and error handling.
- Practice integrating APIs with a database layer.

## Functional Requirements

The API must support:

- Creating, updating, and deleting blog posts.
- Retrieving a single post or the full collection of posts.
- Filtering posts by a search term across `title`, `content`, or `category`.

## Blog Post Schema

Every post contains:

```json
{
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"]
}
```

Persisted responses also include identifiers and timestamps:

```json
{
  "id": 1,
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"],
  "createdAt": "2021-09-01T12:00:00Z",
  "updatedAt": "2021-09-01T12:00:00Z"
}
```

## API Operations

### Create Blog Post

- **Method & URL:** `POST /posts`
- **Behavior:** Validate request body and create a post.
- **Success:** `201 Created` with the persisted post.
- **Failure:** `400 Bad Request` with validation details.

```http
POST /posts
Content-Type: application/json

{
  "title": "My First Blog Post",
  "content": "This is the content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"]
}
```

### Update Blog Post

- **Method & URL:** `PUT /posts/{id}`
- **Behavior:** Replace an existing post with the supplied payload.
- **Success:** `200 OK` with the updated post.
- **Failures:** `400 Bad Request` for validation issues, `404 Not Found` if the post does not exist.

```http
PUT /posts/1
Content-Type: application/json

{
  "title": "My Updated Blog Post",
  "content": "This is the updated content of my first blog post.",
  "category": "Technology",
  "tags": ["Tech", "Programming"]
}
```

### Delete Blog Post

- **Method & URL:** `DELETE /posts/{id}`
- **Success:** `204 No Content`.
- **Failure:** `404 Not Found` if the post does not exist.

```http
DELETE /posts/1
```

### Get Single Blog Post

- **Method & URL:** `GET /posts/{id}`
- **Success:** `200 OK` with the requested post.
- **Failure:** `404 Not Found`.

```http
GET /posts/1
```

### Get All Blog Posts

- **Method & URL:** `GET /posts`
- **Success:** `200 OK` with an array of posts.

```json
[
  {
    "id": 1,
    "title": "My First Blog Post",
    "content": "This is the content of my first blog post.",
    "category": "Technology",
    "tags": ["Tech", "Programming"],
    "createdAt": "2021-09-01T12:00:00Z",
    "updatedAt": "2021-09-01T12:00:00Z"
  },
  {
    "id": 2,
    "title": "My Second Blog Post",
    "content": "This is the content of my second blog post.",
    "category": "Technology",
    "tags": ["Tech", "Programming"],
    "createdAt": "2021-09-01T12:30:00Z",
    "updatedAt": "2021-09-01T12:30:00Z"
  }
]
```

## Filtering Posts

- **Method & URL:** `GET /posts?term={searchTerm}`
- **Behavior:** Perform a wildcard match for the `term` against `title`, `content`, or `category`.

```http
GET /posts?term=tech
```

Return all posts containing the term (case-insensitive) in the specified fields. Pagination, authentication, and authorization are out of scope for this project.

## Running Locally

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and adjust connection details if needed.

3. Start a local Postgres instance (or use the provided `docker-compose.yml`), then apply the SQL migrations:

   ```bash
   python scripts/apply_sql.py migrations/001_create_posts_table.sql
   ```

4. Launch the FastAPI server:

   ```bash
   uvicorn app.main:app --reload
   ```

The interactive docs are available at `http://localhost:8000/docs`.

## Dockerized Setup

The repo ships with a multi-service environment:

```bash
cp .env.example .env
docker compose up --build
```

Once containers are up:

1. Apply migrations inside the API container:

   ```bash
   docker compose run --rm api python scripts/apply_sql.py migrations/001_create_posts_table.sql
   ```

2. Access the API at `http://localhost:8000` and Postgres at `localhost:5432`.

Use `docker compose down` (or `down -v` to wipe volumes) when finished.

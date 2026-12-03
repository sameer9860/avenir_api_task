# Avenir Tech – Backend API Assessment

A REST API built with **Python, Django, and Django REST Framework** that fetches posts from JSONPlaceholder, transforms the response, supports author filtering, and provides author-level statistics.

## Tech Stack

- Python
- Django
- Django REST Framework
- Requests
- JSONPlaceholder API

## Features

- Fetch posts from JSONPlaceholder.
- Rename `userId` to `authorId`.
- Remove the original `id` field.
- Truncate post bodies to a maximum of 100 characters.
- Calculate the word count from the original body.
- Filter posts using the `authorId` query parameter.
- Generate post summaries grouped by author.
- Automated API tests using mocked external API responses.

## Project Setup

### 1. Clone the repository

```bash
git clone https://github.com/sameer9860/avenir_api_task.git
cd avenir_api_task
```

### 2. Create a virtual environment

**Windows (PowerShell / CMD)**

```powershell
python -m venv venv
```

**macOS / Linux (Ubuntu)**

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**Windows (PowerShell)**

```powershell
venv\Scripts\Activate
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\Activate.ps1
```

**Windows (Command Prompt / CMD)**

```cmd
venv\Scripts\activate
```

**macOS / Linux **

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Run the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

### 1. Get all posts

**GET** `/api/posts/`

Fetches and transforms all posts.

### 2. Filter posts by author

**GET** `/api/posts/?authorId=3`

Returns only posts belonging to the specified author.

### 3. Get author summary

**GET** `/api/posts/summary/`

Returns the total number of posts and average word count for each author.

## Transformation Rules

| Original field / data | Output |
|---|---|
| `userId` | `authorId` |
| `id` | Removed |
| `body` | Maximum 100 characters |
| Original `body` | Used to calculate `wordCount` |
| New field | `wordCount` |

## Running Tests

Run the automated tests with:

```bash
python manage.py test posts
```

The tests cover post listing, author filtering, summary calculations, invalid author IDs, and body truncation.

## Deactivate the Virtual Environment

When finished, run:

```bash
deactivate
```

## External API

Data source: [JSONPlaceholder Posts API](https://jsonplaceholder.typicode.com/posts)

## Author

Samir Khatiwada
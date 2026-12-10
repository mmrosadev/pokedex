# PokeAPI Django Spike

This project is a study project and a spike created to learn and practice the fundamental concepts of the Django framework. It uses Docker and Docker Compose for development and integrates with the [PokéAPI](https://pokeapi.co/) to list Pokémon and display their details.

## Project Overview

The application demonstrates how Django views, templates, routing, external HTTP requests, and pagination can be combined in a simple web project. The Pokédex interface retrieves Pokémon data from the public PokéAPI and presents a list of entries with navigation and a details page for each Pokémon.

## Project Structure

```text
config/       Django project configuration and URL routing
pokedex/      Pokédex app, views, templates integration, and API services
static/       CSS styles and static images
templates/    HTML templates
Dockerfile    Docker image configuration
docker-compose.yml
  Development container configuration
```

## Local Commands

### Create the initial database

```bash
python manage.py migrate
```

### Run the development server locally

```bash
python manage.py runserver
```

## Creating the Django Project with Docker and Docker Compose

> Note: The following commands require `docker-compose.yml` and `Dockerfile` to exist in the project root.

### 1. Create the Django project configuration

```bash
docker compose run --rm web django-admin startproject spikepokedjango .
```

### 2. Start the container

```bash
docker compose up
```

This replaces the traditional `python manage.py runserver` command for containerized development.

### 3. Run the initial migrations

```bash
docker compose exec web python manage.py migrate
```

## Useful Django Commands

### 1. Create a new app

```bash
docker compose exec web python manage.py startapp pokedex
```

### 2. Create a migration for model changes

```bash
docker compose exec web python manage.py makemigrations pokedex
```

### 3. Apply migrations

```bash
docker compose exec web python manage.py migrate
```

### 4. Create an administrator account

```bash
docker compose exec web python manage.py createsuperuser
```

### 5. Open the interactive Django shell

```bash
docker compose exec web python manage.py shell
```

### 6. Generate migrations after changing a model

```bash
docker compose exec web python manage.py makemigrations <app-name>
```

## Reusing Templates in Django

Django templates can be reused by creating a **base template**. This is useful when several pages share identical HTML, such as a header or page structure. Django template inheritance uses the `{% block content %}` tag to define replaceable regions and the `{% extends "path/to/base.html" %}` tag to inherit a base layout.

### Practical Example

#### `base.html`

The base template defines the common structure and the location where page-specific content will be inserted.

```html
<a href="{% url 'load_pokemons' %}"><h1>Pokédex</h1></a>

{% block content %}
<!-- The content of another template will be inserted here. -->
{% endblock content %}
```

#### `home.html`

This page inherits the base template and supplies content for the block.

```html
{% extends "base.html" %}

{% block content %}
<p>Pokémon list</p>
{% endblock content %}
```

# Flask Superheroes API

## Description
A Flask REST API for managing superheroes and their powers. This application allows you to track heroes, their powers, and the strength of those powers through a many-to-many relationship.

## Owner
Wise Developer

## Features
- **Hero Management**: View all heroes and individual hero details with their powers
- **Power Management**: View all powers, individual power details, and update power descriptions
- **Hero-Power Associations**: Create associations between heroes and powers with strength ratings
- **Data Validation**: Ensures data integrity with validations on strength values and power descriptions
- **Email Notifications**: Integrated Flask-Mail for sending email notifications
- **RESTful API**: Follows REST conventions for all endpoints

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd CODE-CHALLENGE-WEEK-1
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

5. Seed the database:
```bash
python seed.py
```

6. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5555`

## API Endpoints

### Heroes

#### GET /heroes
Returns a list of all heroes.

**Response:**
```json
[
  {
    "id": 1,
    "name": "Kamala Khan",
    "super_name": "Ms. Marvel"
  }
]
```

#### GET /heroes/:id
Returns details of a specific hero including their powers.

**Response (Success):**
```json
{
  "id": 1,
  "name": "Kamala Khan",
  "super_name": "Ms. Marvel",
  "hero_powers": [...]
}
```

**Response (Not Found):**
```json
{
  "error": "Hero not found"
}
```

### Powers

#### GET /powers
Returns a list of all powers.

#### GET /powers/:id
Returns details of a specific power.

#### PATCH /powers/:id
Updates a power's description.

**Request Body:**
```json
{
  "description": "Valid Updated Description"
}
```

### Hero Powers

#### POST /hero_powers
Creates a new association between a hero and a power.

**Request Body:**
```json
{
  "strength": "Average",
  "power_id": 1,
  "hero_id": 3
}
```

## Validations

- **HeroPower strength**: Must be 'Strong', 'Weak', or 'Average'
- **Power description**: Must be present and at least 20 characters long

## Email Configuration

To enable email functionality, configure the following environment variables:
- `MAIL_SERVER`: Your mail server
- `MAIL_PORT`: Mail server port
- `MAIL_USERNAME`: Your email username
- `MAIL_PASSWORD`: Your email password

## Support
For issues or questions, contact: <your-email@example.com>

## License
MIT License - feel free to use this project for learning purposes.

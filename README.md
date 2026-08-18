# bus_ticket_appp

🚌 Bus Ticket Booking Application

A full-stack Bus Ticket Booking Application built using React.js and Django REST Framework. The application allows users to register, log in, search for available buses, view seats, and book tickets. An admin can manage buses, schedules, seats, and booking information.

📌 Project Overview

The Bus Ticket Booking Application provides an easy-to-use platform for online bus ticket reservations.

Users can:

- Create an account and log in securely.
- Search for available buses.
- View bus details and schedules.
- Check available and booked seats.
- Select seats and book tickets.
- View their booking information.

Administrators can:

- Add, update, and delete buses.
- Manage bus schedules.
- Manage seat availability.
- View and manage booking records.
- Monitor user bookings.

---

🚀 Features

👤 User Features

- User Registration
- User Login and Authentication
- Search Available Buses
- View Bus Details
- View Bus Routes and Schedules
- View Seat Availability
- Select Seats
- Book Tickets
- View Booking History
- Responsive User Interface

🔐 Admin Features

- Admin Dashboard
- Add New Buses
- Update Bus Information
- Delete Buses
- Manage Bus Schedules
- Manage Seats
- View User Bookings
- View Booking History

---

🛠️ Technologies Used

Frontend

- React.js
- JavaScript
- HTML5
- CSS3
- Axios
- React Router

Backend

- Python
- Django
- Django REST Framework

Database

- SQLite / MySQL

Development Tools

- Visual Studio Code
- Git
- GitHub
- Postman

---

🏗️ System Architecture

                    ┌──────────────────────┐
                    │       User           │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   React Frontend     │
                    │                      │
                    │  Login               │
                    │  Bus Search          │
                    │  Seat Selection      │
                    │  Booking             │
                    └──────────┬───────────┘
                               │
                         REST API
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Django REST Backend  │
                    │                      │
                    │ Authentication       │
                    │ Bus Management       │
                    │ Seat Management       │
                    │ Booking Management   │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      Database        │
                    │                      │
                    │ Users                │
                    │ Buses                │
                    │ Schedules            │
                    │ Seats                │
                    │ Bookings             │
                    └──────────────────────┘

---

📂 Project Structure

bus-ticket-booking/
│
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   │
│   ├── project/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   └── booking/
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       ├── urls.py
│       ├── admin.py
│       └── migrations/
│
├── frontend/
│   ├── package.json
│   ├── public/
│   │
│   └── src/
│       ├── components/
│       │   ├── BusList.jsx
│       │   ├── BusSeats.jsx
│       │   ├── LoginForm.jsx
│       │   ├── RegisterForm.jsx
│       │   └── UserBooking.jsx
│       │
│       ├── pages/
│       ├── services/
│       ├── App.jsx
│       └── main.jsx
│
└── README.md

---

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/your-username/bus-ticket-booking.git
cd bus-ticket-booking

---

🔧 Backend Setup

2. Navigate to Backend

cd backend

3. Create a Virtual Environment

python -m venv venv

4. Activate Virtual Environment

Windows:

venv\Scripts\activate

Linux/macOS:

source venv/bin/activate

5. Install Dependencies

pip install -r requirements.txt

6. Apply Migrations

python manage.py makemigrations
python manage.py migrate

7. Create Admin User

python manage.py createsuperuser

Enter the required username, email, and password.

8. Start Django Server

python manage.py runserver

The backend will normally run at:

http://127.0.0.1:8000/

---

💻 Frontend Setup

Open another terminal.

9. Navigate to Frontend

cd frontend

10. Install Dependencies

npm install

11. Start React Application

npm start

If the project uses Vite:

npm run dev

The frontend will normally run at:

http://localhost:3000/

or

http://localhost:5173/

---

🔄 Application Workflow

1. User Registration

The user creates an account by providing required registration details.

User
 ↓
Registration Form
 ↓
Django REST API
 ↓
Database
 ↓
Account Created

2. User Login

The registered user enters their login credentials.

Login Form
 ↓
Authentication API
 ↓
Credential Verification
 ↓
Login Successful
 ↓
Dashboard

3. Bus Search

The user searches for buses based on route and schedule information.

Source + Destination
        ↓
     API Request
        ↓
   Django Backend
        ↓
Available Buses

4. Seat Selection

The user selects a bus and views the available seats.

Bus Selection
      ↓
Seat Layout
      ↓
Available Seats
      ↓
User Selects Seat

5. Ticket Booking

After selecting a seat, the user confirms the booking.

Selected Seat
      ↓
Booking Request
      ↓
Django API
      ↓
Booking Saved
      ↓
Ticket Confirmation

---

🔌 API Overview

The application uses REST APIs to communicate between the React frontend and Django backend.

Example API structure:

Method| Endpoint| Purpose
POST| "/api/register/"| Register user
POST| "/api/login/"| User login
GET| "/api/buses/"| Get available buses
GET| "/api/buses/<id>/"| Get bus details
GET| "/api/seats/<id>/"| Get seat information
POST| "/api/bookings/"| Create booking
GET| "/api/bookings/"| Get booking information

«Update the endpoint names above according to the actual URLs used in your Django project.»

---

🗄️ Main Data Models

User

Stores user account information.

User
 ├── username
 ├── email
 └── password

Bus

Stores information about buses.

Bus
 ├── bus_number
 ├── bus_name
 ├── source
 ├── destination
 └── bus_type

Schedule

Stores bus timing information.

Schedule
 ├── bus
 ├── departure_time
 └── arrival_time

Seat

Stores seat availability.

Seat
 ├── bus
 ├── seat_number
 └── status

Booking

Stores ticket booking information.

Booking
 ├── user
 ├── bus
 ├── seat
 ├── booking_date
 └── status

---

🔐 Security

The application implements basic authentication and authorization mechanisms.

- User authentication
- Protected booking operations
- Admin-only management operations
- Password protection
- API-based communication
- Input validation

---

🧪 Testing

API endpoints can be tested using Postman.

Example workflow:

1. Register User
       ↓
2. Login User
       ↓
3. Search Buses
       ↓
4. Check Seats
       ↓
5. Select Seat
       ↓
6. Create Booking
       ↓
7. Verify Booking

---

🎯 Future Enhancements

The following features can be added in future versions:

- Online payment integration
- Email/SMS ticket confirmation
- PDF ticket generation
- QR-code-based tickets
- Live bus tracking
- Cancellation and refund system
- User reviews and ratings
- Advanced search and filtering
- Booking notifications
- Cloud deployment
- JWT-based authentication
- Improved admin analytics dashboard

---

💡 Key Learning Outcomes

Through this project, I gained practical experience in:

- Full-stack web application development
- React.js component development
- Django REST API development
- REST API integration using Axios
- Database design and management
- User authentication
- CRUD operations
- Seat booking logic
- Frontend-backend communication
- Responsive UI development
- API testing using Postman
- Git and GitHub version control

---

📸 Screenshots

Add screenshots of the application here:

screenshots/
├── login.png
├── register.png
├── dashboard.png
├── bus-search.png
├── seat-selection.png
├── booking.png
└── admin-dashboard.png

Example:

![Login Page](screenshots/login.png)

![Bus Search](screenshots/bus-search.png)

![Seat Selection](screenshots/seat-selection.png)

![Booking Page](screenshots/booking.png)

---

👨‍💻 Developer

Gonela Aravind

MCA Graduate | Python Developer | Full-Stack Developer

Skills

- Python
- Django
- Django REST Framework
- React.js
- JavaScript
- HTML
- CSS
- SQL
- Git & GitHub

---

📄 License

This project is developed for educational and portfolio purposes.

You are free to modify and improve the project for learning purposes.

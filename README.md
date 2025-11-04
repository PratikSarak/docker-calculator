# 🐳 Docker Calculator Project
### 🧮 A simple Python calculator app containerized with Docker

---

## 📘 About the Project
This is a beginner-friendly project that demonstrates how to containerize a Python application using **Docker**.  
It performs basic arithmetic operations — **Addition, Subtraction, Multiplication, and Division** — inside a lightweight Docker container.

---

## 🚀 Technologies Used
- 🐍 **Python 3.12 (Slim Version)**
- 🐳 **Docker**
- 💻 **Linux / Ubuntu Terminal**

---

## 🛠️ Project Structure

docker-calculator/

├── app.py

├── Dockerfile

└── README.md

---

## ⚙️ How to Run the Project

### 1️⃣ Clone this repository
```bash
git clone https://github.com/PratikSarak/docker-calculator.git
cd docker-calculator
```
### 2️⃣ Build the Docker image 
```bash
docker build -t docker-calculator .
```
### 3️⃣ Run the container
```bash
docker run -it docker-calculator
```
### 🧾 Example Output
```sql
Simple Calculator using Python and Docker
Enter first number: 5
Enter second number: 2
Enter operation (+, -, *, /): *
Result: 10.0
```
### 🧠 Dockerfile Explained
```dockerfile
# Use official Python base image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Copy all project files into the container
COPY . .

# Run the application
CMD ["python", "app.py"]
```
### Explanation:
- FROM → Chooses the Python base image

- WORKDIR → Sets working directory inside container

- COPY → Copies all local files into the container

- CMD → Command that runs when the container starts
### 🔗 Connect With Me
👤 Pratik Sarak
  
📧 pratiksarak7@gmail.com

🌐 [LinkedIn Profile](https://www.linkedin.com/in/pratik-sarak-b91986194/)

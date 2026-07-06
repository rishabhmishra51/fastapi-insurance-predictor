# Insurance Premium Category Predictor

A full-stack web application that predicts insurance premium categories based on health and lifestyle factors.

## Features

- 🏥 Real-time health metrics analysis (BMI calculation)
- 🔮 Intelligent rule-based prediction system
- 📊 Interactive Streamlit frontend with detailed insights
- ⚡ FastAPI backend with auto-generated API documentation
- 🐳 Docker containerization for easy deployment
- ☁️ AWS EC2 deployment ready
- 📋 Complete patient management system

## Technology Stack

**Backend:**
- FastAPI (Python REST framework)
- Uvicorn (ASGI server)
- Pydantic (Data validation)
- Pandas (Data processing)

**Frontend:**
- Streamlit (Python UI framework)
- Requests (HTTP client)
- Custom CSS styling

**DevOps:**
- Docker & Dockerfile
- Docker Hub (Image registry)
- AWS EC2 (Cloud hosting)

## Project Structure

```
fastapi-demo-api/
├── main.py                  # FastAPI backend with all endpoints
├── frontend.py              # Streamlit frontend application
├── requirements.txt         # Python dependencies
├── Dockerfile              # Backend container configuration
├── Dockerfile.streamlit    # Frontend container configuration
├── patients.json           # Patient database
├── insurance.csv           # Insurance reference data
├── README.md              # Project documentation
└── LICENSE                # MIT License
```

## API Endpoints

### Health & Information APIs
- `GET /` - Health check and welcome message
- `GET /about` - API description
- `GET /health` - API health status

### Insurance Prediction API
- `POST /predict` - Predict insurance premium category based on health profile

### Patient Management APIs - Read Operations
- `GET /view` - View all patients
- `GET /patient/{patient_id}` - View specific patient details
- `GET /sort` - Sort patients by health metrics (height, weight, BMI)

### Patient Management APIs - Write Operations
- `POST /create` - Create new patient record
- `PUT /edit/{patient_id}` - Update patient information
- `DELETE /delete/{patient_id}` - Delete patient record

### API Documentation
- `GET /docs` - Swagger UI (Interactive API documentation)

## Quick Start

### Local Development

**Prerequisites:**
- Python 3.9+
- pip or conda

**Backend Setup:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run backend
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

**Frontend Setup (in another terminal):**
```bash
# Activate virtual environment (if not already active)
source venv/bin/activate

# Run frontend
streamlit run frontend.py
```

**Access:**
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:8501

### Docker Deployment

**Build Images:**
```bash
# Build backend image
docker build -t fastapi-insurance:latest .

# Build frontend image
docker build -f Dockerfile.streamlit -t streamlit-insurance:latest .
```

**Run Containers:**
```bash
# Run backend
docker run -d -p 8000:8000 fastapi-insurance:latest

# Run frontend (replace YOUR_IP with your actual IP)
docker run -d -p 8501:8501 -e API_URL=http://YOUR_IP:8000 streamlit-insurance:latest
```

## Sample API Requests

### 1. Health Check
```bash
curl http://localhost:8000/
```

### 2. Predict Insurance Premium
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 35,
    "weight": 75,
    "height": 1.75,
    "income_lpa": 12,
    "smoker": false,
    "city": "Mumbai",
    "occupation": "private_job"
  }'
```

**Response:**
```json
{
  "predicted_category": "Low"
}
```

### 3. Create Patient
```bash
curl -X POST http://localhost:8000/create \
  -H "Content-Type: application/json" \
  -d '{
    "id": "P123",
    "name": "John Doe",
    "age": 45,
    "weight": 80,
    "height": 1.80,
    "city": "Delhi",
    "gender": "male"
  }'
```

### 4. View All Patients
```bash
curl http://localhost:8000/view
```

### 5. Sort Patients by BMI
```bash
curl "http://localhost:8000/sort?sort_by=bmi&order=desc"
```

## Prediction Categories Explained

| Category | Risk Level | Description |
|----------|-----------|-------------|
| **Low** | ✅ Low Risk | Healthy profile, lower insurance premium |
| **Medium** | ⚠️ Moderate Risk | Some health risk factors present |
| **High** | 🔴 High Risk | Multiple risk factors, higher premium |

## How Prediction Works

The prediction algorithm considers multiple factors:

### Risk Scoring System
- **Age Factor:** Young (1pt) → Adult (2pts) → Middle-aged (3pts) → Senior (4pts)
- **BMI Factor:** High BMI (>30) adds 2 points, overweight (>25) adds 1 point
- **Lifestyle:** Smoking + high BMI = 3 points, either one = 1 point
- **Income:** Low income adds risk points
- **City Tier:** Tier 1 cities add 1 point

### Final Calculation
- **Score ≤ 4:** Low premium category
- **Score 5-7:** Medium premium category
- **Score > 7:** High premium category

## Deployment on AWS EC2

### Step 1: Launch EC2 Instance
1. AWS Console → EC2 → Launch Instance
2. Choose Ubuntu 20.04 LTS
3. Open ports 8000 (backend) and 8501 (frontend)

### Step 2: Connect and Deploy
```bash
# SSH into instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Install Docker
sudo apt update
sudo apt install docker.io -y
sudo usermod -aG docker $USER

# Pull images
docker pull rishabhmishra19/fastapi-demo-api:latest
docker pull rishabhmishra19/streamlit-insurance:latest

# Run containers
docker run -d -p 8000:8000 rishabhmishra19/fastapi-demo-api:latest
docker run -d -p 8501:8501 -e API_URL=http://YOUR_EC2_IP:8000 \
  rishabhmishra19/streamlit-insurance:latest
```

### Live Deployment
- **Backend:** http://172.31.35.55:8000/docs
- **Frontend:** http://172.31.35.55:8501

## Docker Hub Images

- **Backend:** `rishabhmishra19/fastapi-demo-api:latest`
- **Frontend:** `rishabhmishra19/streamlit-insurance:latest`

## Troubleshooting

### Backend Issues
```bash
# Check logs
docker logs <container-id>

# Restart container
docker restart <container-id>
```

### Frontend Connection Error
- Verify API_URL environment variable is correct
- Check AWS security group allows ports 8000, 8501
- Ensure backend container is running

### Port Already in Use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

## Project Features in Detail

### Health Analysis Dashboard
- Real-time BMI calculation
- Lifestyle risk assessment
- Age group classification
- Income level analysis
- Visual health indicators

### Patient Management System
- Create, read, update, delete patient records
- Sort patients by health metrics
- Persistent JSON data storage
- Input validation with Pydantic

### Insurance Premium Prediction
- Rule-based prediction algorithm
- Multi-factor risk assessment
- Detailed prediction breakdown
- Support for ML model integration

## Future Enhancements

- [ ] PostgreSQL database integration
- [ ] User authentication (JWT tokens)
- [ ] Advanced ML model implementation
- [ ] Data analytics dashboard
- [ ] Email notifications
- [ ] Payment integration
- [ ] Mobile app (React Native)
- [ ] Monitoring and logging (ELK stack)
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Kubernetes deployment

## Technologies Explained

### FastAPI
- Modern, fast Python framework for building APIs
- Automatic interactive API documentation (Swagger UI)
- Built-in data validation with Pydantic
- Excellent performance

### Streamlit
- Rapid development of data science web apps
- No frontend expertise needed
- Real-time interactivity
- Clean, professional UI

### Docker
- Containerization for consistent deployment
- Works on any machine with Docker installed
- Easy scaling and management

### AWS EC2
- Scalable cloud computing
- Pay-as-you-go pricing
- Easy deployment and management

## Learning Outcomes

By studying this project, you'll learn:
✅ Full-stack web development
✅ REST API design patterns
✅ Frontend UI development
✅ Docker containerization
✅ Cloud deployment (AWS)
✅ DevOps practices
✅ Data processing
✅ Error handling and validation
✅ CORS and security
✅ Production-ready code

## Performance Metrics

- **API Response Time:** <100ms
- **Prediction Time:** <50ms
- **Container Startup:** <5 seconds
- **Supports:** Concurrent requests with proper error handling

## Security Features

- CORS middleware for secure cross-origin requests
- Input validation with Pydantic
- Error handling for edge cases
- Environment variable configuration
- Containerized isolation

## Installation on Different OS

### Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

## Author

**Rishabh Mishra**
- GitHub: https://github.com/rishabhmishra7570
- Email: rishabhmishra7570@gmail.com
- Location: India

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- FastAPI community for excellent documentation
- Streamlit for making frontend development easy
- AWS for cloud infrastructure
- Python community for amazing libraries

---

**Made with ❤️ for learning, development, and production deployment**

Last Updated: July 6, 2026

# Week 7 - Automated Testing and Deployment

## Project Name
DevInsight AI Lite

## Student Information
- Name: Nibal Ahmad Saleh Jaber
- Student ID: 202310540
- University: Jadara University

## 1. Objective

Automate application testing and deploy the application
using free cloud hosting and persistent database storage.

## 2. Automated Testing

The project uses Pytest to test:

- API endpoints
- CRUD operations
- Input validation
- Authentication
- Authorization
- AI classification
- Duplicate detection

## 3. Continuous Integration

GitHub Actions automatically runs tests on pushes
and pull requests to the main branch.

The CI workflow completed successfully.

[GitHub Actions](https://github.com/nibalahmad9-beep/DevInsight-AI-Lite/actions)

## 4. Deployment Environment

| Component | Technology |
|-----------|------------|
| Backend | FastAPI |
| Frontend | HTML, CSS, Jinja2 |
| Database | PostgreSQL |
| Database Hosting | Neon |
| Application Hosting | Render |
| Machine Learning | Scikit-learn |
| Testing | Pytest |
| CI | GitHub Actions |

## 5. Deployment Configuration

### Build Command

    pip install -r requirements.txt

### Start Command

    python -m uvicorn backend.main:app --host 0.0.0.0 --port $PORT

### Environment Variables

- DATABASE_URL
- SECRET_KEY

Sensitive credentials are stored in Render environment
variables and excluded from the source code.

## 6. Live Application

[Live Website](https://devinsight-ai-lite-20pc.onrender.com/login)

[Dashboard](https://devinsight-ai-lite-20pc.onrender.com/dashboard)

[Health Check](https://devinsight-ai-lite-20pc.onrender.com/health)

[API Documentation](https://devinsight-ai-lite-20pc.onrender.com/docs)

## 7. Deployment Verification

| Test | Result |
|------|--------|
| GitHub Actions | Passed |
| Application Deployment | Passed |
| Health Check | Passed |
| Issue Creation | Passed |
| AI Model Loading | Passed |
| AI Classification | Passed |
| Data Persistence After Redeployment | Passed |

## 8. Data Persistence Test

A new issue was created on the deployed application.

- Issue ID: 1
- Title: Database Connection Error
- Priority: High
- Status: Open
- AI Category: Database

The application was redeployed on Render.

After redeployment, the same issue remained available
in the dashboard, confirming data persistence.

## 9. Cold Start Behavior

Render's free instance may enter sleep mode after
inactivity. The first request may take 50 seconds
or longer while the application restarts.

## 10. Limitations

- Limited free hosting resources.
- Possible cold-start delays.
- Limited machine learning dataset.
- The application is intended for educational use.

## 11. Conclusion

DevInsight AI Lite was successfully deployed online
with automated testing, AI integration and persistent
database storage.
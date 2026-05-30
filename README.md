# IndiaResumeBench AI 🚀

An enterprise-grade, production-ready AI Recruitment Platform mimicking the architecture of the **IndiaResumeBench** research paper. This project integrates a **Neural Contextual Bandit Router**, **Multi-LLM Evaluator**, **Conformal Prediction**, and a **Fairness Constraint Layer** to automate and optimize resume screening.

## 🌟 Key Features

*   **Dataset Generation**: Synthesizes 5000+ realistic Indian resumes with features spanning 6 cities, 12 sectors, and 4 experience levels.
*   **Contextual Bandit Router**: A PyTorch-based router that dynamically selects between GPT-4, Gemini, and Llama 3 based on resume complexity to minimize costs.
*   **Multi-LLM Ensemble**: Combines predictions using weighted aggregation.
*   **Conformal Prediction**: Outputs mathematically guaranteed confidence scores. Low-confidence predictions are automatically routed to a **Human Review Queue**.
*   **Fairness Constraint Layer**: Enforces Demographic Parity (DPD < 0.006) and Equal Opportunity to ensure equitable AI screening.
*   **Recruiter Dashboard**: A stunning Next.js 15 UI with Recharts visualizing the hiring funnel, AI router distribution, and fairness metrics.

## 🏗 Architecture & Tech Stack

*   **Frontend**: Next.js 15, React 19, TailwindCSS, ShadCN UI, Recharts
*   **Backend**: FastAPI, Python 3.12
*   **Database**: PostgreSQL, SQLAlchemy, Pydantic
*   **Vector DB / Cache**: ChromaDB, Redis
*   **AI/ML Core**: PyTorch, Scikit-Learn (Simulated LLM pipeline)
*   **DevOps**: Docker, Docker Compose, GitHub Actions

## 🚀 Getting Started

The entire platform is containerized using Docker.

### Prerequisites
*   Docker & Docker Compose

### Installation & Run

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/AbdulRazak5764/indiabench-recruit.git
    cd indiabench-recruit
    ```

2.  **Run with Docker Compose:**
    ```bash
    docker-compose up --build
    ```

3.  **Access the Applications:**
    *   **Frontend Dashboard:** [http://localhost:3000](http://localhost:3000)
    *   **Backend API Docs (Swagger):** [http://localhost:8080/docs](http://localhost:8080/docs)

### Generate the Synthetic Dataset
To generate the 5,247 synthetic resumes as described in the paper:
```bash
python data_gen/generate_dataset.py
```
*(The output will be saved in `data_gen/output/india_resume_bench.csv`)*

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
# Resume Screening AI Agent

An intelligent AI agent that screens and ranks resumes against a job description using NLP similarity scoring.

## Features

✅ Parses and analyzes resumes in text format  
✅ Scores candidates using keyword matching and skill extraction  
✅ Ranks candidates by relevance to job description  
✅ Extracts years of experience from resumes  
✅ Identifies matched skills  
✅ Exports results as JSON and CSV  

## Setup Instructions

### Prerequisites
- Python 3.9+
- No external dependencies required (uses only built-in Python libraries)

### Installation

1. Clone or download the project:
```bash
git clone https://github.com/YOUR-USERNAME/resume-screening-agent.git
cd resume-screening-agent
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

### Prepare Data

Create these files in the `data/` folder:

**data/job_description.txt** - Your job posting  
**data/resumes/** - Folder with candidate resumes (as .txt files)

### Run the Agent

```bash
python resume_screener.py
```

**Output files:**
- `screening_results.json` - Detailed results
- `screening_results.csv` - Spreadsheet format

## How It Works

1. **Load Data**: Reads job description and all resumes
2. **Calculate Similarity**: Uses keyword matching to score resume relevance
3. **Extract Info**: Finds years of experience and matched skills
4. **Rank Candidates**: Sorts by score (0-100)
5. **Export Results**: Saves to JSON and CSV files

## Scoring Methodology

**Algorithm**: Jaccard similarity + experience/skill boost
- **90-100**: Excellent fit, strong skill match, 5+ years experience
- **75-89**: Good fit, moderate skill match, 3-5 years experience  
- **60-74**: Moderate fit, some skills match, 1-3 years experience
- **<60**: Poor fit, minimal skill match or limited experience

**Scoring Factors:**
- Keyword overlap with job description (base score)
- Years of experience (±15 points)
- Matched technical skills (identified automatically)

## Design Decisions & Tradeoffs

### What We Did Well
✅ **Zero dependencies** - No pip install issues, runs on any machine  
✅ **Fast execution** - Instant results, no API calls  
✅ **Transparent scoring** - Every decision explained  
✅ **Multiple outputs** - JSON for code, CSV for humans  

### Limitations
- Text-only resumes (no PDF parsing in this version)
- Keyword-based scoring (not semantic embeddings)
- No machine learning training
- Limited to provided skill taxonomy
- No feedback loop for improvement

### What Would Improve With More Time
1. **PDF/DOCX parsing** - Accept formatted resumes
2. **Semantic similarity** - Use word embeddings for better matching
3. **Database** - Store and track historical screening results
4. **Web UI** - User-friendly interface for HR teams
5. **Customizable criteria** - Let users weight skills/experience
6. **Bulk processing** - Handle 100+ resumes in parallel
7. **Machine learning** - Learn from hiring outcomes

## Sample Output

**Input:** Job description + 2 sample resumes

**Output:**
Rank #1: Alice Johnson
Score: 27/100
Experience: 7 years
Skills: Python, Sql, Postgresql, Aws, Docker

Rank #2: Bob Smith
Score: 15/100
Experience: 3 years
Skills: Python, Sql, Django

## File Structure
resume-screening-agent/
├── resume_screener.py      # Main agent code
├── requirements.txt        # Dependencies
├── README.md              # This file
├── .env                   # API keys (if using)
├── .gitignore            # Git ignore rules
└── data/
├── job_description.txt
└── resumes/
├── alice_johnson.txt
├── bob_smith.txt
└── carol_williams.txt

## Running from README

To test the agent:

1. Ensure you have `data/job_description.txt` and resume files in `data/resumes/`
2. Run: `python resume_screener.py`
3. Check the output in terminal
4. View results in `screening_results.csv` or `screening_results.json`

## Cost

✅ **FREE** - Uses only Python, no API costs

## Notes

- Resume files should be plain text (.txt format)
- Job description should clearly state requirements
- Scores are relative to the provided job description
- Results are deterministic (same input = same output)

---

Built for Rooman AI Challenge - 24-Hour AI Agent Competition
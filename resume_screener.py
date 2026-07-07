import os
import json
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ResumeScreeningAgent:
    def __init__(self):
        self.job_description = None
        self.resumes = {}
        self.results = []
    
    def load_job_description(self, jd_path):
        """Load the job description from a text file."""
        with open(jd_path, 'r') as f:
            self.job_description = f.read()
        print(f"✅ Job description loaded ({len(self.job_description)} characters)")
    
    def load_resumes(self, resume_folder):
        """Load all resumes from a folder (supports .txt files)."""
        resume_path = Path(resume_folder)
        for resume_file in resume_path.glob("*.txt"):
            with open(resume_file, 'r') as f:
                self.resumes[resume_file.stem] = f.read()
        print(f"✅ Loaded {len(self.resumes)} resumes")
    
    def calculate_similarity(self, text1, text2):
        """Calculate similarity between two texts using keyword matching."""
        # Convert to lowercase and split into words
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        # Find common words
        common = words1.intersection(words2)
        
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'is', 'was', 'are', 'be', 'been', 'being'}
        common = common - stop_words
        
        # Calculate Jaccard similarity
        if len(words1) == 0 or len(words2) == 0:
            return 0
        
        union = words1.union(words2)
        similarity = len(common) / len(union)
        return similarity
    
    def extract_experience_years(self, text):
        """Extract estimated years of experience from resume text."""
        import re
        # Look for patterns like "5 years", "10 years", etc.
        matches = re.findall(r'(\d+)\s+years?', text.lower())
        if matches:
            return max([int(m) for m in matches])
        # Count job positions as ~2 years each
        job_markers = ['engineer', 'developer', 'manager', 'architect', 'lead', 'senior']
        count = sum(text.lower().count(marker) for marker in job_markers)
        return max(1, count)
    
    def extract_skills(self, resume_text, jd_text):
        """Extract skills mentioned in both resume and job description."""
        tech_skills = [
            'python', 'java', 'javascript', 'c++', 'sql', 'postgresql', 'mysql',
            'aws', 'gcp', 'azure', 'docker', 'kubernetes', 'git', 'linux',
            'rest', 'api', 'graphql', 'fastapi', 'django', 'react', 'node',
            'machine learning', 'data science', 'ai', 'tensorflow', 'leadership'
        ]
        
        resume_lower = resume_text.lower()
        jd_lower = jd_text.lower()
        
        matched_skills = []
        for skill in tech_skills:
            if skill in resume_lower and skill in jd_lower:
                matched_skills.append(skill.title())
        
        return matched_skills[:5]  # Top 5 matched skills
    
    def screen_resumes(self):
        """Score and rank resumes using similarity scoring."""
        if not self.job_description or not self.resumes:
            print("❌ Error: Load job description and resumes first")
            return
        
        print("\n🔍 Screening resumes...\n")
        
        # Compare each resume to job description
        for candidate_name, resume_text in self.resumes.items():
            # Calculate similarity score
            similarity = self.calculate_similarity(self.job_description, resume_text)
            score = int(similarity * 100)  # Convert to 0-100 scale
            
            # Extract additional info
            experience_years = self.extract_experience_years(resume_text)
            matched_skills = self.extract_skills(resume_text, self.job_description)
            
            # Boost score based on experience (5+ years is good)
            if experience_years >= 5:
                score = min(100, score + 15)
            elif experience_years >= 3:
                score = min(100, score + 5)
            else:
                score = max(0, score - 10)
            
            # Create result
            result = {
                "candidate": candidate_name.replace('_', ' ').title(),
                "score": score,
                "key_skills": matched_skills,
                "experience_years": experience_years,
                "education": "See resume for details",
                "reasoning": f"Experience: {experience_years} years. Matched skills: {', '.join(matched_skills) if matched_skills else 'Limited match'}. Relevance to JD: {int(similarity*100)}%"
            }
            
            self.results.append(result)
            print(f"  {candidate_name}: {score}/100")
        
        # Sort by score
        self.results.sort(key=lambda x: x.get('score', 0), reverse=True)
        print(f"\n✅ Screening complete. {len(self.results)} candidates scored.\n")
    
    def save_results(self):
        """Save results to files."""
        with open("screening_results.json", 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"✅ Results saved to screening_results.json")
        
        import csv
        with open("screening_results.csv", 'w', newline='') as f:
            if not self.results:
                return
            fieldnames = ["Rank", "Candidate", "Score", "Experience (Years)", "Key Skills", "Education", "Reasoning"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            
            for rank, result in enumerate(self.results, 1):
                writer.writerow({
                    "Rank": rank,
                    "Candidate": result.get("candidate", "Unknown"),
                    "Score": result.get("score", "N/A"),
                    "Experience (Years)": result.get("experience_years", "N/A"),
                    "Key Skills": ", ".join(result.get("key_skills", [])),
                    "Education": result.get("education", "N/A"),
                    "Reasoning": result.get("reasoning", "")
                })
        print(f"✅ CSV results saved to screening_results.csv")
    
    def display_results(self):
        """Display results in terminal."""
        print("\n" + "="*80)
        print("RESUME SCREENING RESULTS - RANKED BY SCORE")
        print("="*80 + "\n")
        
        for rank, result in enumerate(self.results, 1):
            print(f"Rank #{rank}: {result.get('candidate', 'Unknown')}")
            print(f"  Score: {result.get('score', 'N/A')}/100")
            print(f"  Experience: {result.get('experience_years', 'N/A')} years")
            print(f"  Skills: {', '.join(result.get('key_skills', [])) if result.get('key_skills') else 'N/A'}")
            print(f"  Reasoning: {result.get('reasoning', 'N/A')}\n")


def main():
    """Main function to run the resume screening agent."""
    agent = ResumeScreeningAgent()
    
    jd_path = "data/job_description.txt"
    resumes_folder = "data/resumes"
    
    if not Path(jd_path).exists():
        print(f"❌ Job description not found at {jd_path}")
        return
    
    if not Path(resumes_folder).exists():
        print(f"❌ Resumes folder not found at {resumes_folder}")
        return
    
    agent.load_job_description(jd_path)
    agent.load_resumes(resumes_folder)
    agent.screen_resumes()
    agent.display_results()
    agent.save_results()


if __name__ == "__main__":
    main()
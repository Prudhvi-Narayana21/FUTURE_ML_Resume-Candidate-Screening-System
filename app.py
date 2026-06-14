from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>AI Resume Candidate Screening System</h1>
    <p>Welcome to the project.</p>
    """

@app.route('/screen', methods=['POST'])
def screen():
    resume_text = request.form.get('resume')

    if not resume_text:
        return {"message": "No resume provided"}

    score = len(resume_text.split())

    return {
        "resume_score": score,
        "status": "Screening Completed"
    }

if __name__ == '__main__':
    app.run(debug=True)

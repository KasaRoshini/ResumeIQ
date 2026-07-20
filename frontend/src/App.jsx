import "./App.css";
import { useState } from "react";
import axios from "axios";
import jsPDF from "jspdf";
import html2canvas from "html2canvas";

function App() {
  const [file, setFile] = useState(null);
  const [jd, setJd] = useState("");
  const [result, setResult] = useState(null);

  const [matchScore, setMatchScore] = useState("");
  const [missingSkills, setMissingSkills] = useState([]);
  const [suggestions, setSuggestions] = useState([]);
  const [questions, setQuestions] = useState([]);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const analyzeResume = async () => {
    if (!file) {
      alert("Please select a resume.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      // Upload Resume
      const uploadResponse = await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      setResult(uploadResponse.data);

      if (jd.trim() !== "") {
        // Match Resume
        const matchResponse = await axios.post(
          "http://127.0.0.1:8000/match",
          {
            resume_text: uploadResponse.data.resume_text,
            job_description: jd,
          }
        );

        setMatchScore(matchResponse.data.match_score);
        setMissingSkills(matchResponse.data.missing_skills);
        setSuggestions(matchResponse.data.suggestions);

        // Interview Questions
        const interviewResponse = await axios.post(
          "http://127.0.0.1:8000/interview",
          {
            resume_text: uploadResponse.data.resume_text,
            job_description: jd,
          }
        );

        setQuestions(interviewResponse.data.questions);
      } else {
        setMatchScore("");
        setMissingSkills([]);
        setSuggestions([]);
        setQuestions([]);
      }

    } catch (error) {
      console.log(error);
      alert("Upload Failed!");
    }
  };

  // Download PDF
  const downloadReport = async () => {

    const input = document.getElementById("report");

    const canvas = await html2canvas(input);

    const imgData = canvas.toDataURL("image/png");

    const pdf = new jsPDF("p", "mm", "a4");

    const pdfWidth = pdf.internal.pageSize.getWidth();

    const pdfHeight = (canvas.height * pdfWidth) / canvas.width;

    pdf.addImage(imgData, "PNG", 0, 0, pdfWidth, pdfHeight);

    pdf.save("ResumeIQ_Report.pdf");
  };

  return (
    <div className="container">

      <h1>ResumeIQ</h1>

      <h3>AI Resume Analyzer & Mock Interview Platform</h3>

      <hr />

      <h2>Upload Resume</h2>

      <input
        type="file"
        onChange={handleFileChange}
      />

      <h2>Paste Job Description</h2>

      <textarea
        placeholder="Paste Job Description Here..."
        value={jd}
        onChange={(e) => setJd(e.target.value)}
      ></textarea>

      <br />
      <br />

      <button onClick={analyzeResume}>
        Analyze Resume
      </button>

      {result && (

        <div id="report" className="result-card">

          <h2>Resume Analysis</h2>

          <div className="score-box">

            <div className="score">
              <p>ATS Score</p>
              <h1>{result.ats_score}%</h1>
            </div>

            <div className="score">
              <p>Match Score</p>
              <h1>{matchScore || "N/A"}</h1>
            </div>

          </div>

          <hr />

          <h3>Candidate Details</h3>

          <p><b>Name:</b> {result.name}</p>
          <p><b>Email:</b> {result.email}</p>
          <p><b>Phone:</b> {result.phone}</p>

          <h3>Skills</h3>

          <ul>
            {result.skills.map((skill, index) => (
              <li key={index}>{skill}</li>
            ))}
          </ul>

          <h3>Missing Skills</h3>

          {missingSkills.length > 0 ? (
            <ul>
              {missingSkills.map((skill, index) => (
                <li key={index}>{skill}</li>
              ))}
            </ul>
          ) : (
            <p>No Missing Skills</p>
          )}

          <h3>Suggestions</h3>

          {suggestions.length > 0 ? (
            <ul>
              {suggestions.map((item, index) => (
                <li key={index}>{item}</li>
              ))}
            </ul>
          ) : (
            <p>No Suggestions</p>
          )}

          <h3>AI Mock Interview Questions</h3>

          {questions.length > 0 ? (
            <ol>
              {questions.map((question, index) => (
                <li key={index}>{question}</li>
              ))}
            </ol>
          ) : (
            <p>No Interview Questions</p>
          )}

          <br />

          <button onClick={downloadReport}>
            Download Report
          </button>

        </div>

      )}

    </div>
  );
}

export default App;
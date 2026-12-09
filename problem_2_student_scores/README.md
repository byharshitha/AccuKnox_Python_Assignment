# Problem 2 - Student Scores

The student details are kept in `students.json`. The API in `api_server.py` sends these details when the `/students` address is requested. `student_scores.py` gets the data, calculates the average score and creates `scores_chart.svg`.

Open two terminals in this folder.

Terminal 1:

```bash
python api_server.py
```

Terminal 2:

```bash
python student_scores.py
```

Open `scores_chart.svg` in a browser to view the chart. The program uses Python's built-in modules.

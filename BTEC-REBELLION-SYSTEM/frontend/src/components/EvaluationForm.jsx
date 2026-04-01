import React from 'react';

const EvaluationForm = () => {
    const [task, setTask] = React.useState('');
    const [criteria, setCriteria] = React.useState('');
    const [feedback, setFeedback] = React.useState('');

    const handleSubmit = async (e) => {
        e.preventDefault();
        // Submit evaluation logic here
        console.log('Submitting evaluation:', { task, criteria });
    };

    return (
        <form onSubmit={handleSubmit}>
            <h2>نموذج التقييم</h2>
            <textarea
                value={task}
                onChange={(e) => setTask(e.target.value)}
                placeholder="المهمة..."
            />
            <input
                type="text"
                value={criteria}
                onChange={(e) => setCriteria(e.target.value)}
                placeholder="المعايير..."
            />
            <button type="submit">تقييم</button>
            {feedback && <p>{feedback}</p>}
        </form>
    );
};

export default EvaluationForm;

import React, { useState } from 'react';

const Evaluation = () => {
    const [evaluationData, setEvaluationData] = useState(null);

    const handleEvaluate = async (taskId) => {
        // Evaluation logic here
        console.log('Evaluating task:', taskId);
    };

    return (
        <div className="evaluation-container">
            <h2>تقييم المهام</h2>
            <button onClick={() => handleEvaluate(1)}>تقييم</button>
        </div>
    );
};

export default Evaluation;

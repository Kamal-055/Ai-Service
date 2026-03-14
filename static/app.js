// Speech Evaluation System - Frontend JavaScript
console.log('=== Speech Evaluation System v3.4 Loading ===');

let mediaRecorder;
let audioChunks = [];
let recordedBlob = null;
let uploadedFile = null;
let textInput = null;

// DOM elements
const recordButton = document.getElementById('recordButton');
const audioUpload = document.getElementById('audioUpload');
const textInputElement = document.getElementById('textInput');
const textWordCount = document.getElementById('textWordCount');
const submitButton = document.getElementById('submitButton');
const inputSection = document.getElementById('inputSection');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const statusMessage = document.getElementById('statusMessage');
const recordingStatus = document.getElementById('recordingStatus');
const fileName = document.getElementById('fileName');

console.log('DOM Elements loaded:', {
    recordButton: !!recordButton,
    audioUpload: !!audioUpload,
    textInputElement: !!textInputElement,
    submitButton: !!submitButton,
    textWordCount: !!textWordCount
});

// Recording functionality
recordButton.addEventListener('click', async () => {
    if (!mediaRecorder || mediaRecorder.state === 'inactive') {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);
            
            mediaRecorder.ondataavailable = (event) => {
                audioChunks.push(event.data);
            };
            
            mediaRecorder.onstop = () => {
                recordedBlob = new Blob(audioChunks, { type: 'audio/webm' });
                audioChunks = [];
                uploadedFile = null; // Clear uploaded file if recording
                submitButton.disabled = false;
                recordingStatus.textContent = 'Recording saved! Click "Analyze Speech" to continue.';
                recordingStatus.style.color = '#28a745';
                
                // Stop all tracks
                stream.getTracks().forEach(track => track.stop());
            };
            
            mediaRecorder.start();
            recordButton.textContent = 'Stop Recording';
            recordButton.classList.add('recording');
            recordingStatus.textContent = 'Recording in progress...';
            recordingStatus.style.color = '#dc3545';
            
        } catch (error) {
            showStatus('error', 'Could not access microphone. Please check permissions.');
            console.error('Microphone error:', error);
        }
    } else {
        // Stop recording
        mediaRecorder.stop();
        recordButton.textContent = 'Start Recording';
        recordButton.classList.remove('recording');
    }
});

// File upload functionality
audioUpload.addEventListener('change', (event) => {
    const file = event.target.files[0];
    if (file) {
        uploadedFile = file;
        recordedBlob = null; // Clear recorded audio if uploading
        textInput = null; // Clear text input
        fileName.textContent = `Selected: ${file.name}`;
        fileName.style.color = '#28a745';
        submitButton.disabled = false;
        
        // Reset recording status
        recordingStatus.textContent = '';
        textInputElement.value = ''; // Clear text area
        textWordCount.textContent = '';
    }
});

// Text input functionality
if (textInputElement) {
    textInputElement.addEventListener('input', (event) => {
        const text = event.target.value.trim();
        console.log('Text input detected, length:', text.length);
        
        if (text.length > 0) {
            textInput = text;
            recordedBlob = null; // Clear recorded audio
            uploadedFile = null; // Clear uploaded file
            
            // Update word count
            const wordCount = text.split(/\s+/).filter(word => word.length > 0).length;
            textWordCount.textContent = `${wordCount} words`;
            textWordCount.style.color = '#667eea';
            
            console.log('Enabling submit button, word count:', wordCount);
            submitButton.disabled = false;
            submitButton.style.opacity = '1';
            submitButton.style.pointerEvents = 'auto';
            console.log('Button disabled state:', submitButton.disabled);
            
            // Reset other inputs
            recordingStatus.textContent = '';
            fileName.textContent = '';
        } else {
            textInput = null;
            textWordCount.textContent = '';
            submitButton.disabled = true;
            submitButton.style.opacity = '';
            submitButton.style.pointerEvents = '';
        }
    });
} else {
    console.error('Text input element not found');
}

// Submit for analysis
submitButton.addEventListener('click', async () => {
    // Check if we have text input
    if (textInput) {
        await analyzeText(textInput);
        return;
    }
    
    // Otherwise, check for audio
    const audioToAnalyze = recordedBlob || uploadedFile;
    
    if (!audioToAnalyze) {
        showStatus('error', 'Please record audio, upload a file, or paste text first.');
        return;
    }
    
    // Show loading
    inputSection.style.display = 'none';
    loadingSection.classList.add('active');
    resultsSection.classList.remove('active');
    statusMessage.style.display = 'none';
    
    // Prepare form data
    const formData = new FormData();
    
    if (recordedBlob) {
        formData.append('audio', recordedBlob, 'recording.webm');
    } else {
        formData.append('audio', uploadedFile);
    }
    
    try {
        // Send to backend
        const response = await fetch('http://localhost:8000/analyze-speech', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Analysis failed');
        }
        
        const data = await response.json();
        console.log('Received data:', data);
        
        // Display results
        try {
            displayResults(data);
            console.log('displayResults completed successfully');
        } catch (err) {
            console.error('Error in displayResults:', err);
            throw err;
        }
        
        loadingSection.classList.remove('active');
        resultsSection.classList.add('active');
        console.log('Results section made visible');
        
    } catch (error) {
        loadingSection.classList.remove('active');
        inputSection.style.display = 'block';
        showStatus('error', `Error: ${error.message}`);
        console.error('Analysis error:', error);
    }
});

// Analyze pasted text
async function analyzeText(text) {
    // Show loading
    inputSection.style.display = 'none';
    loadingSection.classList.add('active');
    resultsSection.classList.remove('active');
    statusMessage.style.display = 'none';
    
    try {
        // Send to backend
        const response = await fetch('http://localhost:8000/analyze-text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: text,
                duration: null  // Let backend estimate
            })
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Analysis failed');
        }
        
        const data = await response.json();
        console.log('Received data:', data);
        
        // Display results
        try {
            displayResults(data);
            console.log('displayResults completed successfully');
        } catch (err) {
            console.error('Error in displayResults:', err);
            throw err;
        }
        
        loadingSection.classList.remove('active');
        resultsSection.classList.add('active');
        console.log('Results section made visible');
        
    } catch (error) {
        loadingSection.classList.remove('active');
        inputSection.style.display = 'block';
        showStatus('error', `Error: ${error.message}`);
        console.error('Analysis error:', error);
    }
}

function displayResults(data) {
    console.log('displayResults called with data:', data);
    const results = document.getElementById('resultsSection');
    console.log('resultsSection element:', results);
    
    const html = `
        <div class="score-display">
            <h2>Your Speech Score</h2>
            <div class="score-number">${data.score.overall.toFixed(1)}</div>
            <div class="score-grade">Grade: ${data.score.grade}</div>
            ${data.score.rhetorical_bonus > 0 ? `<p style="color: #28a745; font-weight: bold;">+${data.score.rhetorical_bonus} Rhetorical Bonus!</p>` : ''}
            <p style="margin-top: 15px; font-size: 1.1em;">Speech Type: ${capitalizeFirst(data.metadata.speech_type)}</p>
            ${data.metadata.is_rhetorical ? '<p style="color: #667eea; font-weight: bold;">🎯 Rhetorical Speech Detected</p>' : ''}
        </div>

        <div class="section">
            <h3>📝 Transcript</h3>
            <div class="transcript-box">
                ${data.transcript}
            </div>
            <p style="margin-top: 10px;">
                <strong>Duration:</strong> ${data.metadata.duration.toFixed(1)}s | 
                <strong>Words:</strong> ${data.metadata.word_count} |
                <strong>Quality:</strong> ${capitalizeFirst(data.metadata.transcription_quality)}
            </p>
        </div>

        <div class="section">
            <h3>📊 Performance Breakdown</h3>
            <div class="metric-grid">
                ${createMetricCard('Grammar', data.score.breakdown.grammar.score, data.score.breakdown.grammar.contribution)}
                ${createMetricCard('Fluency', data.score.breakdown.fluency.score, data.score.breakdown.fluency.contribution)}
                ${createMetricCard('Vocabulary', data.score.breakdown.vocabulary.score, data.score.breakdown.vocabulary.contribution)}
                ${createMetricCard('Clarity', data.score.breakdown.clarity.score, data.score.breakdown.clarity.contribution)}
                ${createMetricCard('Confidence', data.score.breakdown.confidence.score, data.score.breakdown.confidence.contribution)}
            </div>
        </div>

        <div class="section">
            <h3>📈 Detailed Analysis</h3>
            <div class="metric-grid">
                <div class="metric-card">
                    <h4>Words Per Minute</h4>
                    <div class="metric-value">${data.analysis.fluency.wpm ? data.analysis.fluency.wpm.toFixed(1) : 'N/A'}</div>
                    <p style="font-size: 0.85em; color: #666; margin-top: 5px;">${capitalizeFirst(data.analysis.fluency.wpm_assessment)}</p>
                </div>
                <div class="metric-card">
                    <h4>Lexical Diversity</h4>
                    <div class="metric-value">${(data.analysis.vocabulary.lexical_diversity * 100).toFixed(1)}%</div>
                </div>
                <div class="metric-card">
                    <h4>Grammar Errors</h4>
                    <div class="metric-value">${data.analysis.grammar.error_count}</div>
                    <p style="font-size: 0.85em; color: #666; margin-top: 5px;">Real structural errors</p>
                </div>
                <div class="metric-card">
                    <h4>Rhetorical Devices</h4>
                    <div class="metric-value">${data.analysis.rhetoric.device_count}</div>
                    <p style="font-size: 0.85em; color: #666; margin-top: 5px;">Persuasive score: ${data.analysis.rhetoric.persuasive_score.toFixed(0)}</p>
                </div>
            </div>
        </div>

        ${createGrammarSection(data.analysis.grammar)}
        ${createFluencySection(data.analysis.fluency)}
        ${createVocabularySection(data.analysis.vocabulary)}
        ${createRhetoricSection(data.analysis.rhetoric, data.persuasive_message)}
        ${createImprovementPlanNew(data.improvement_plan, data.overall_message, data.score.grade)}

        <div style="text-align: center; margin-top: 30px; display: flex; gap: 15px; justify-content: center; flex-wrap: wrap;">
            <button class="submit-button" onclick="resetAnalysis()" style="width: auto; padding: 15px 40px;">Analyze Another Speech</button>
            <button class="metrics-button" onclick="window.location.href='/static/metrics.html'" style="width: auto; padding: 15px 40px; background: #667eea; color: white; border: none; border-radius: 50px; font-size: 1.2em; cursor: pointer; transition: all 0.3s;">📊 Learn About Metrics</button>
        </div>
    `;
    
    results.innerHTML = html;
    console.log('Results HTML set successfully, length:', html.length);
}

function createGrammarSection(grammar) {
    if (grammar.error_count === 0) {
        return `
            <div class="section">
                <h3>✏️ Grammar Analysis</h3>
                <p style="color: #28a745; font-weight: bold;">✓ Excellent! No significant grammar errors detected.</p>
            </div>
        `;
    }
    
    const errorId = 'grammar-errors-' + Date.now();
    const hasMore = grammar.error_count > 5;
    
    return `
        <div class="section">
            <h3>✏️ Grammar Analysis</h3>
            <p><strong>${grammar.error_count} real grammar error(s) found:</strong></p>
            <ul class="issue-list" id="${errorId}">
                ${grammar.real_errors.slice(0, 5).map(error => `
                    <li class="issue-item">
                        <strong>${error.type.replace(/_/g, ' ')}</strong>: ${error.suggestion}
                        ${error.context ? `<br><em style="color: #666;">"${error.context}"</em>` : ''}
                        <span class="severity-badge severity-${error.severity}">${error.severity}</span>
                    </li>
                `).join('')}
                ${hasMore ? `
                    <div class="hidden-errors" style="display: none;">
                        ${grammar.real_errors.slice(5).map(error => `
                            <li class="issue-item">
                                <strong>${error.type.replace(/_/g, ' ')}</strong>: ${error.suggestion}
                                ${error.context ? `<br><em style="color: #666;">"${error.context}"</em>` : ''}
                                <span class="severity-badge severity-${error.severity}">${error.severity}</span>
                            </li>
                        `).join('')}
                    </div>
                ` : ''}
            </ul>
            ${hasMore ? `
                <p style="margin-top: 10px;">
                    <button class="expand-button" onclick="toggleErrors('${errorId}')">
                        <span class="show-more">Show ${grammar.error_count - 5} more errors ▼</span>
                        <span class="show-less" style="display: none;">Show less ▲</span>
                    </button>
                </p>
            ` : ''}
        </div>
    `;
}

function createFluencySection(fluency) {
    const fillerId = 'filler-words-' + Date.now();
    const hasMoreFillers = fluency.filler_analysis.filler_count > 5;
    
    return `
        <div class="section">
            <h3>🎯 Fluency Analysis</h3>
            <p><strong>Overall Fluency Score:</strong> ${fluency.score.toFixed(1)}/100</p>
            
            ${fluency.wpm ? `
                <p style="margin-top: 10px;">
                    <strong>Speaking Rate:</strong> ${fluency.wpm.toFixed(1)} words/minute 
                    (${capitalizeFirst(fluency.wpm_assessment)})
                </p>
            ` : ''}
            
            <div style="margin-top: 15px;">
                <strong>Filler Words Analysis:</strong>
                <p style="margin-top: 5px;">
                    Found ${fluency.filler_analysis.filler_count} filler words 
                    (${(fluency.filler_analysis.filler_rate * 100).toFixed(2)}% of speech)
                    - ${capitalizeFirst(fluency.filler_analysis.assessment)}
                </p>
                ${fluency.filler_analysis.filler_count > 0 ? `
                    <div style="margin-top: 10px;" id="${fillerId}">
                        ${fluency.filler_analysis.fillers.slice(0, 5).map(f => 
                            `<span style="background: #ffebee; padding: 3px 8px; border-radius: 3px; margin-right: 5px; display: inline-block; margin-top: 5px;">${f.word}</span>`
                        ).join('')}
                        ${hasMoreFillers ? `
                            <div class="hidden-errors" style="display: none;">
                                ${fluency.filler_analysis.fillers.slice(5).map(f => 
                                    `<span style="background: #ffebee; padding: 3px 8px; border-radius: 3px; margin-right: 5px; display: inline-block; margin-top: 5px;">${f.word}</span>`
                                ).join('')}
                            </div>
                        ` : ''}
                    </div>
                    ${hasMoreFillers ? `
                        <p style="margin-top: 10px;">
                            <button class="expand-button" onclick="toggleErrors('${fillerId}')">
                                <span class="show-more">Show ${fluency.filler_analysis.filler_count - 5} more filler words ▼</span>
                                <span class="show-less" style="display: none;">Show less ▲</span>
                            </button>
                        </p>
                    ` : ''}
                ` : ''}
            </div>
        </div>
    `;
}

function createVocabularySection(vocabulary) {
    return `
        <div class="section">
            <h3>📚 Vocabulary Analysis</h3>
            <p><strong>Score:</strong> ${vocabulary.score.toFixed(1)}/100</p>
            <p style="margin-top: 10px;"><strong>Lexical Diversity:</strong> ${(vocabulary.lexical_diversity * 100).toFixed(1)}%</p>
            <p><strong>Unique words:</strong> ${vocabulary.unique_content_words} of ${vocabulary.total_content_words} content words</p>
            
            <div style="margin-top: 15px;">
                <strong>Word Distribution:</strong>
                <div style="margin-top: 10px;">
                    <div style="display: inline-block; margin-right: 20px;">
                        <span style="color: #666;">Common:</span> 
                        <strong>${vocabulary.word_distribution.common_percentage.toFixed(1)}%</strong>
                    </div>
                    <div style="display: inline-block; margin-right: 20px;">
                        <span style="color: #667eea;">Academic:</span> 
                        <strong>${vocabulary.word_distribution.academic_percentage.toFixed(1)}%</strong>
                    </div>
                    <div style="display: inline-block;">
                        <span style="color: #28a745;">Advanced:</span> 
                        <strong>${vocabulary.word_distribution.advanced_percentage.toFixed(1)}%</strong>
                    </div>
                </div>
            </div>
            
            ${vocabulary.sophisticated_words && vocabulary.sophisticated_words.length > 0 ? `
                <div style="margin-top: 15px;">
                    <strong>Sophisticated Words Used:</strong>
                    <div style="margin-top: 10px;">
                        ${vocabulary.sophisticated_words.split(', ').map(word => 
                            `<span style="background: #e3f2fd; padding: 5px 10px; border-radius: 3px; margin-right: 5px; display: inline-block; margin-top: 5px;">${word}</span>`
                        ).join('')}
                    </div>
                </div>
            ` : ''}
        </div>
    `;
}

function createRhetoricSection(rhetoric, persuasiveMessage) {
    // Use persuasive message from backend (single source of truth)
    const messageColor = rhetoric.persuasive_score < 30 ? '#dc3545' : 
                         rhetoric.persuasive_score < 70 ? '#ffc107' : '#28a745';
    
    if (rhetoric.device_count === 0) {
        return `
            <div class="section">
                <h3>🎭 Rhetorical Devices</h3>
                <p style="color: ${messageColor}; font-weight: bold;">${persuasiveMessage}</p>
                <p style="margin-top: 10px;"><strong>Persuasive Score:</strong> ${rhetoric.persuasive_score.toFixed(0)}/100</p>
                <p style="margin-top: 10px;">Consider using techniques like repetition, rhetorical questions, or parallel structure to make your speech more persuasive.</p>
            </div>
        `;
    }
    
    const devices = rhetoric.devices_detected;
    const devicesList = [];
    
    if (devices.anaphora && devices.anaphora.length > 0) {
        devicesList.push({
            name: 'Anaphora',
            description: 'Repetition at beginning of sentences',
            examples: devices.anaphora.map(a => a.repeated_phrase)
        });
    }
    
    if (devices.epistrophe && devices.epistrophe.length > 0) {
        devicesList.push({
            name: 'Epistrophe',
            description: 'Repetition at end of sentences',
            examples: devices.epistrophe.map(e => e.repeated_phrase)
        });
    }
    
    if (devices.parallelism && devices.parallelism.length > 0) {
        devicesList.push({
            name: 'Parallelism',
            description: 'Similar grammatical structures',
            examples: [`${devices.parallelism.length} instance(s) found`]
        });
    }
    
    if (devices.tricolon && devices.tricolon.length > 0) {
        devicesList.push({
            name: 'Tricolon',
            description: 'Series of three elements',
            examples: devices.tricolon.map(t => t.elements.join(', '))
        });
    }
    
    if (devices.rhetorical_questions && devices.rhetorical_questions.length > 0) {
        devicesList.push({
            name: 'Rhetorical Questions',
            description: 'Questions for effect',
            examples: devices.rhetorical_questions.map(q => q.question).slice(0, 2)
        });
    }
    
    return `
        <div class="section">
            <h3>🎭 Rhetorical Devices Detected</h3>
            <p style="color: ${messageColor}; font-weight: bold;">${persuasiveMessage}</p>
            <p style="margin-top: 10px;"><strong>Persuasive Score:</strong> ${rhetoric.persuasive_score.toFixed(0)}/100</p>
            
            <div style="margin-top: 15px;">
                ${devicesList.map(device => `
                    <div style="background: #f0f7ff; padding: 15px; border-radius: 5px; margin-top: 10px; border-left: 4px solid #667eea;">
                        <strong>${device.name}</strong> - <em>${device.description}</em>
                        <div style="margin-top: 8px; font-size: 0.95em;">
                            ${device.examples.map(ex => `<div style="margin-top: 5px;">• "${ex}"</div>`).join('')}
                        </div>
                    </div>
                `).join('')}
            </div>
        </div>
    `;
}

function createImprovementPlanNew(plan, overallMessage, grade) {
    // Handle simple array of strings (current backend format)
    const isSimpleArray = Array.isArray(plan) && (plan.length === 0 || typeof plan[0] === 'string');
    
    // Use grade to determine message color
    const color = (grade === 'A' || grade === 'B') ? '#28a745' : 
                  (grade === 'C') ? '#ffc107' : '#dc3545';
    // Use backend overall message (single source of truth) - no fallback
    const message = overallMessage;
    
    if (isSimpleArray) {
        // Simple array format - display overall assessment + suggestions as list
        return `
            <div class="section">
                <h3>🎯 Overall Assessment</h3>
                <p style="color: ${color}; font-weight: bold;">${message}</p>
                
                ${plan && plan.length > 0 ? `
                    <div style="margin-top: 20px;">
                        <strong>Key Insights:</strong>
                        <ul style="margin-top: 10px; padding-left: 20px; line-height: 1.8;">
                            ${plan.map(suggestion => `<li>${suggestion}</li>`).join('')}
                        </ul>
                    </div>
                ` : ''}
            </div>
        `;
    }
    
    // Legacy structured format (for backward compatibility)
    if (!plan || !plan.suggestions || plan.suggestions.length === 0) {
        return `
            <div class="section">
                <h3>🎯 Overall Assessment</h3>
                <p style="color: ${color}; font-weight: bold;">${message}</p>
            </div>
        `;
    }
    
    const priorities = plan.priorities || [];
    const positiveFeedback = plan.suggestions.filter(s => s.severity === 'positive');
    const improvements = plan.suggestions.filter(s => s.severity !== 'positive');
    
    return `
        <div class="section">
            <h3>🎯 Your Personalized Improvement Plan</h3>
            
            ${priorities.length > 0 ? `
                <p><strong>Priority Focus Areas:</strong> ${priorities.map(capitalizeFirst).join(', ')}</p>
            ` : ''}
            
            ${positiveFeedback.length > 0 ? `
                <div style="background: #e8f5e9; padding: 15px; border-radius: 5px; margin-top: 15px; border-left: 4px solid #28a745;">
                    <strong>✓ Strengths:</strong>
                    ${positiveFeedback.map(s => `<p style="margin-top: 8px;">• ${s.suggestion}</p>`).join('')}
                </div>
            ` : ''}
            
            ${improvements.length > 0 ? `
                <div style="margin-top: 15px;">
                    <strong>Areas for Improvement:</strong>
                    ${improvements.map(s => `
                        <div style="background: #fff3cd; padding: 15px; border-radius: 5px; margin-top: 10px; border-left: 4px solid #ffc107;">
                            <strong>${capitalizeFirst(s.category)}:</strong> ${capitalizeFirst(s.issue.replace(/_/g, ' '))}
                            <p style="margin-top: 8px;">${s.suggestion}</p>
                            <span class="severity-badge severity-${s.severity}">${s.severity}</span>
                        </div>
                    `).join('')}
                </div>
            ` : ''}
        </div>
    `;
}

function createMetricCard(title, score, contribution) {
    const color = score >= 80 ? '#28a745' : score >= 60 ? '#ffc107' : '#dc3545';
    return `
        <div class="metric-card">
            <h4>${title}</h4>
            <div class="metric-value" style="color: ${color};">${score.toFixed(1)}</div>
            <p style="font-size: 0.9em; color: #666; margin-top: 5px;">Contributes ${contribution.toFixed(1)} points</p>
        </div>
    `;
}

function createFeedbackSection(title, feedback) {
    if (!feedback.summary) return '';
    
    return `
        <div class="section">
            <h3>${title}</h3>
            <p><strong>${feedback.summary}</strong></p>
            ${feedback.details && feedback.details.length > 0 ? `
                <ul style="margin-top: 10px; padding-left: 20px;">
                    ${feedback.details.map(detail => `<li>${detail}</li>`).join('')}
                </ul>
            ` : ''}
            ${feedback.suggestions && feedback.suggestions.length > 0 ? `
                <div style="margin-top: 15px;">
                    <strong>Suggestions:</strong>
                    <ul style="padding-left: 20px;">
                        ${feedback.suggestions.map(suggestion => `<li>${suggestion}</li>`).join('')}
                    </ul>
                </div>
            ` : ''}
            ${feedback.common_fillers && feedback.common_fillers.length > 0 ? `
                <div style="margin-top: 10px;">
                    <strong>Common fillers detected:</strong>
                    ${feedback.common_fillers.map(f => `<span style="background: #ffebee; padding: 3px 8px; border-radius: 3px; margin-right: 5px; display: inline-block; margin-top: 5px;">${f.word} (${f.count}x)</span>`).join('')}
                </div>
            ` : ''}
        </div>
    `;
}

function createImprovementPlan(plan) {
    if (!plan || plan.length === 0) return '';
    
    return `
        <div class="section">
            <h3>🎯 Your Personalized Improvement Plan</h3>
            <div class="improvement-plan">
                ${plan.map(item => `
                    <div class="improvement-item">
                        <span class="priority-badge priority-${item.priority}">Priority ${item.priority}</span>
                        <strong>${item.area}</strong>
                        <p style="margin-top: 8px;">${item.action}</p>
                        <p style="margin-top: 5px; font-style: italic; color: #667eea;"><strong>Exercise:</strong> ${item.exercise}</p>
                    </div>
                `).join('')}
            </div>
        </div>
    `;
}

function createIssuesSection(title, issues) {
    if (issues.length === 0) return '';
    
    const issueId = 'issues-' + title.replace(/\s+/g, '-').toLowerCase() + '-' + Date.now();
    const hasMore = issues.length > 5;
    
    return `
        <div class="section">
            <h3>⚠️ ${title} (${issues.length} found)</h3>
            <ul class="issue-list" id="${issueId}">
                ${issues.slice(0, 5).map(issue => `
                    <li class="issue-item">
                        <strong>${issue.type.replace(/_/g, ' ')}</strong>: ${issue.issue}
                        ${issue.sentence ? `<br><em style="color: #666;">"${issue.sentence}"</em>` : ''}
                    </li>
                `).join('')}
                ${hasMore ? `
                    <div class="hidden-errors" style="display: none;">
                        ${issues.slice(5).map(issue => `
                            <li class="issue-item">
                                <strong>${issue.type.replace(/_/g, ' ')}</strong>: ${issue.issue}
                                ${issue.sentence ? `<br><em style="color: #666;">"${issue.sentence}"</em>` : ''}
                            </li>
                        `).join('')}
                    </div>
                ` : ''}
            </ul>
            ${hasMore ? `
                <p style="margin-top: 10px;">
                    <button class="expand-button" onclick="toggleErrors('${issueId}')">
                        <span class="show-more">Show ${issues.length - 5} more ▼</span>
                        <span class="show-less" style="display: none;">Show less ▲</span>
                    </button>
                </p>
            ` : ''}
        </div>
    `;
}

function createRepeatedWordsSection(repeatedWords) {
    return `
        <div class="section">
            <h3>🔄 Most Repeated Words</h3>
            <div style="margin-top: 15px;">
                ${repeatedWords.map(item => `
                    <span style="background: #fff3cd; padding: 8px 15px; border-radius: 5px; margin-right: 10px; margin-bottom: 10px; display: inline-block; border: 1px solid #ffc107;">
                        <strong>${item.word}</strong> (${item.count} times)
                    </span>
                `).join('')}
            </div>
        </div>
    `;
}

function showStatus(type, message) {
    statusMessage.className = `status-message ${type}`;
    statusMessage.textContent = message;
    statusMessage.style.display = 'block';
    
    setTimeout(() => {
        statusMessage.style.display = 'none';
    }, 5000);
}

function resetAnalysis() {
    inputSection.style.display = 'block';
    resultsSection.classList.remove('active');
    submitButton.disabled = true;
    recordedBlob = null;
    uploadedFile = null;
    textInput = null;
    fileName.textContent = '';
    recordingStatus.textContent = '';
    textWordCount.textContent = '';
    audioUpload.value = '';
    textInputElement.value = '';
    recordButton.textContent = 'Start Recording';
    recordButton.classList.remove('recording');
}

function toggleErrors(containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    
    const hiddenErrors = container.querySelector('.hidden-errors');
    const showMoreBtn = container.parentElement.querySelector('.show-more');
    const showLessBtn = container.parentElement.querySelector('.show-less');
    
    if (hiddenErrors && showMoreBtn && showLessBtn) {
        if (hiddenErrors.style.display === 'none') {
            // Expand
            hiddenErrors.style.display = 'block';
            showMoreBtn.style.display = 'none';
            showLessBtn.style.display = 'inline';
        } else {
            // Collapse
            hiddenErrors.style.display = 'none';
            showMoreBtn.style.display = 'inline';
            showLessBtn.style.display = 'none';
        }
    }
}

function capitalizeFirst(str) {
    if (!str || typeof str !== 'string') return str || '';
    return str.charAt(0).toUpperCase() + str.slice(1);
}

// Initial setup
console.log('Speech Evaluation System loaded');

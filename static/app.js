const languageSelect = document.getElementById("language");
const questionInput = document.getElementById("question");

const micButton = document.getElementById("mic-button");
const voiceStatus = document.getElementById("voice-status");

const speakButton = document.getElementById("speak-answer");
const stopButton = document.getElementById("stop-answer");
const speechStatus = document.getElementById("speech-status");

let recognition = null;

function selectedLanguage() {
    return languageSelect.value === "ta" ? "ta-IN" : "en-IN";
}


// Voice input
if (micButton && questionInput) {
    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (SpeechRecognition) {
        recognition = new SpeechRecognition();

        recognition.continuous = false;
        recognition.interimResults = false;

        micButton.addEventListener("click", () => {
            recognition.lang = selectedLanguage();

            try {
                recognition.start();
                voiceStatus.textContent = "Listening... Please speak.";
                micButton.disabled = true;
            } catch (error) {
                voiceStatus.textContent =
                    "Microphone is busy. Please try again.";
            }
        });

        recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;

            questionInput.value = transcript;
            voiceStatus.textContent = "Speech recognized. Press Ask Question.";
            questionInput.focus();
        };

        recognition.onerror = (event) => {
            voiceStatus.textContent =
                event.error === "not-allowed"
                    ? "Please allow microphone access in your browser."
                    : "Voice input could not be completed. Please type your question.";
        };

        recognition.onend = () => {
            micButton.disabled = false;
        };

    } else {
        micButton.disabled = true;
        voiceStatus.textContent =
            "Voice recognition is not supported in this browser. Please type your question.";
    }
}


// Spoken answer
if (speakButton) {
    speakButton.addEventListener("click", () => {
        const answer = document.getElementById("answer-text");

        if (!answer || !("speechSynthesis" in window)) {
            speechStatus.textContent =
                "Spoken answers are not supported in this browser.";
            return;
        }

        window.speechSynthesis.cancel();

        const utterance = new SpeechSynthesisUtterance(
            answer.textContent
        );

        utterance.lang = selectedLanguage();
        utterance.rate = 0.9;

        utterance.onstart = () => {
            speechStatus.textContent = "Reading the answer...";
        };

        utterance.onend = () => {
            speechStatus.textContent = "Finished reading.";
        };

        utterance.onerror = () => {
            speechStatus.textContent =
                "Could not read the answer aloud.";
        };

        window.speechSynthesis.speak(utterance);
    });
}


// Stop spoken answer
if (stopButton) {
    stopButton.addEventListener("click", () => {
        if ("speechSynthesis" in window) {
            window.speechSynthesis.cancel();
            speechStatus.textContent = "Speech stopped.";
        }
    });
}
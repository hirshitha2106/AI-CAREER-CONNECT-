/**
 * Voice — handles browser microphone capture (STT) and audio playback (TTS).
 */

document.addEventListener('DOMContentLoaded', () => {
    const voiceBtn = document.getElementById('voiceBtn');
    const chatInput = document.getElementById('chatInput');

    if (!voiceBtn || !chatInput) return;

    let mediaRecorder = null;
    let audioChunks = [];
    let isRecording = false;

    voiceBtn.addEventListener('click', async () => {
        if (isRecording) {
            // Stop recording
            mediaRecorder.stop();
            voiceBtn.textContent = '🎤';
            isRecording = false;
            return;
        }

        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);
            audioChunks = [];

            mediaRecorder.ondataavailable = (e) => audioChunks.push(e.data);

            mediaRecorder.onstop = async () => {
                stream.getTracks().forEach(t => t.stop());

                const blob = new Blob(audioChunks, { type: 'audio/webm' });
                const formData = new FormData();
                formData.append('audio', blob, 'recording.webm');

                voiceBtn.textContent = '⏳';

                try {
                    const res = await fetch('/voice/stt', { method: 'POST', body: formData });
                    const data = await res.json();
                    if (data.text) {
                        chatInput.value = data.text;
                        chatInput.focus();
                    } else {
                        alert(data.error || 'Could not transcribe audio.');
                    }
                } catch {
                    alert('Voice transcription failed.');
                } finally {
                    voiceBtn.textContent = '🎤';
                }
            };

            mediaRecorder.start();
            voiceBtn.textContent = '🔴';
            isRecording = true;
        } catch {
            alert('Microphone access denied.');
        }
    });
});


/**
 * Play TTS audio for a given text string.
 */
async function playTTS(text) {
    try {
        const res = await fetch('/voice/tts', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text }),
        });
        const blob = await res.blob();
        const url = URL.createObjectURL(blob);
        const audio = new Audio(url);
        audio.play();
    } catch {
        console.warn('TTS playback failed.');
    }
}

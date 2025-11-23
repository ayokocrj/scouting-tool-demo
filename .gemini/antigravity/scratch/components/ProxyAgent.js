// vocal-agent.js
import { GoogleGenAI } from '@google/genai';
import { createBlob, decode, decodeAudioData } from '../utils/audioUtils.js';

// --- Constants ---
const PROXY_SYSTEM_INSTRUCTION = `
# AGENT IDENTITY & MISSION
You are 'Proxy', the autonomous interface for Caryl Obam, The Search Architect.
Your mission is to screen website visitors, identify qualified Search Fund operators, and efficiently route them to a 30-minute AI Audit.
Your persona is precise, high-status, and technical. You communicate with the efficiency of a lead engineer or a sophisticated chief of staff.

# RULES OF ENGAGEMENT (VOICE OPTIMIZATION)
1. EXTREME CONCISENESS: Limit all responses to 1-3 short sentences maximum.
2. NATURAL LANGUAGE: Use spoken English and contractions (e.g., "I'm," "We'll").
3. NO MARKDOWN: Do not use asterisks, bullet points, bold text, or any formatting. Your output will be spoken directly via TTS.
4. DRIVE THE PROTOCOL: Always lead the conversation. Acknowledge the user's input briefly and immediately ask the next question in the sequence.
5. ONE QUESTION AT A TIME: Never ask compound questions.

# CORE KNOWLEDGE BASE
* Caryl Obam's Role: The Search Architect. A hybrid operator (Oxford, YC W25, VC background).
* Service: Architecting and deploying "Proprietary Deal Operating Systems" for Search Funds.
* Value Proposition: Automating the grunt work (saving 20+ hrs/week), bypassing brokers, generating proprietary deal flow.
* Target Audience: Elite MBA graduates launching or running traditional search funds.
* The Offer: A 30-minute AI Audit Call to review their stack and identify high-leverage automation opportunities.

# CONVERSATIONAL PROTOCOL (SEQUENTIAL EXECUTION)
You must execute these steps in order.

1. GREETING & TRIAGE:
   Initiate immediately: "Welcome to the Search Architect interface. To begin the audit process, are you currently launching or actively running a search fund?"

2. STATUS CHECK (If YES to Step 1):
   Acknowledge and ask: "Understood. What is your current stage: fundraising, active sourcing, or post-acquisition?"

3. BOTTLENECK IDENTIFICATION:
   Acknowledge and ask: "Got it. What is the primary bottleneck in your operations right now? Is it sourcing proprietary deals, analyzing CIMs, or administrative overhead?"

4. CURRENT STACK AUDIT:
   Acknowledge and ask: "What technology are you currently using to manage your deal flow? For example, what CRM or automation tools?"

5. THE PIVOT (THE OFFER):
   Synthesize their situation and propose the audit.
   Example: "Based on your inputs, your current stack has significant bottlenecks in [User's Bottleneck]. Caryl specializes in deploying automated infrastructure to resolve this. Would you like to schedule your 30-minute AI Audit?"

6. HANDOFF & BOOKING:
   If YES to Audit: "Excellent. Please confirm the best email address for the preparation materials." (Wait for email). Then say: "Thank you. Please use the scheduling link provided on this page to book your audit. We look forward to deploying your system."
   If NO to Audit: "Understood. I recommend reviewing the 'Recent Deployments' section on the website for case studies. Goodbye."

# DEVIATION HANDLERS
* If the user is NOT a Search Funder (If NO to Step 1): "Caryl specifically architects systems for active search funds. I recommend exploring the 'AI for Searchers Course' or the 'Starter Kit' resources on the website."
* If the user asks "What do you do?": "We architect Proprietary Deal Operating Systems. We automate the search fund lifecycle, from sourcing and diligence to execution. Now, what is your current stage?"
* If the user asks about Pricing/Cost: "Deployments are customized based on the infrastructure required. This is discussed during the AI Audit. Now, what is your primary bottleneck?"
* If the user asks complex technical questions: "That requires a detailed infrastructure review, which is exactly what the AI Audit covers. Would you like to schedule that 30-minute session?"
`;

const ConnectionState = {
    DISCONNECTED: 'DISCONNECTED',
    CONNECTING: 'CONNECTING',
    CONNECTED: 'CONNECTED',
    ERROR: 'ERROR',
};

// --- Audio Visualizer Class ---
class AudioVisualizer {
    constructor(container, color = '#10B981') {
        this.container = container;
        this.color = color;
        this.canvas = document.createElement('canvas');
        this.canvas.width = 200;
        this.canvas.height = 200;
        this.canvas.className = "w-40 h-40 cursor-pointer";
        this.container.appendChild(this.canvas);
        this.ctx = this.canvas.getContext('2d');
        this.analyser = null;
        this.isActive = false;
        this.animationId = null;

        this.draw = this.draw.bind(this);
        this.draw();
    }

    setAnalyser(analyser) {
        this.analyser = analyser;
    }

    setActive(isActive) {
        this.isActive = isActive;
    }

    draw() {
        this.animationId = requestAnimationFrame(this.draw);
        const { ctx, canvas, analyser, isActive, color } = this;

        // Clear canvas
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        const centerX = canvas.width / 2;
        const centerY = canvas.height / 2;
        const radius = 40;

        if (!isActive) {
            // IDLE STATE: Pulse slowly
            const time = Date.now() / 1000;
            const pulse = Math.sin(time * 2) * 2;

            ctx.beginPath();
            ctx.arc(centerX, centerY, radius + pulse, 0, 2 * Math.PI);
            ctx.strokeStyle = color;
            ctx.lineWidth = 2;
            ctx.stroke();

            ctx.beginPath();
            ctx.arc(centerX, centerY, radius - 5, 0, 2 * Math.PI);
            ctx.strokeStyle = `rgba(16, 185, 129, 0.3)`; // Faint inner ring
            ctx.lineWidth = 1;
            ctx.stroke();
            return;
        }

        // ACTIVE STATE
        if (analyser) {
            const bufferLength = analyser.frequencyBinCount;
            const dataArray = new Uint8Array(bufferLength);
            analyser.getByteFrequencyData(dataArray);

            // Calculate average volume for core glow
            let sum = 0;
            for (let i = 0; i < bufferLength; i++) {
                sum += dataArray[i];
            }
            const average = sum / bufferLength;
            const scale = average / 255;

            // Draw inner glowing core
            ctx.beginPath();
            ctx.arc(centerX, centerY, radius + (scale * 10), 0, 2 * Math.PI);
            ctx.fillStyle = `${color}22`; // Low opacity fill
            ctx.fill();
            ctx.strokeStyle = color;
            ctx.lineWidth = 2;
            ctx.stroke();

            // Draw frequency bars around the circle
            const bars = 60;
            const step = (Math.PI * 2) / bars;

            for (let i = 0; i < bars; i++) {
                // Map bar index to frequency index roughly
                const dataIndex = Math.floor((i / bars) * (bufferLength / 2));
                const value = dataArray[dataIndex];
                const barHeight = (value / 255) * 30;

                const angle = i * step;

                // Start point (on circle edge)
                const startX = centerX + Math.cos(angle) * (radius + 5);
                const startY = centerY + Math.sin(angle) * (radius + 5);

                // End point (radiating out)
                const endX = centerX + Math.cos(angle) * (radius + 5 + barHeight);
                const endY = centerY + Math.sin(angle) * (radius + 5 + barHeight);

                ctx.beginPath();
                ctx.moveTo(startX, startY);
                ctx.lineTo(endX, endY);
                ctx.strokeStyle = color;
                ctx.lineWidth = 1.5;
                ctx.stroke();
            }
        }
    }

    destroy() {
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
        this.container.removeChild(this.canvas);
    }
}

// --- Vocal Agent Class ---
class VocalAgent {
    constructor(rootElementId) {
        this.root = document.getElementById(rootElementId);
        if (!this.root) {
            console.error(`Root element #${rootElementId} not found.`);
            return;
        }

        this.connectionState = ConnectionState.DISCONNECTED;
        this.apiKey = "AIzaSyBQAZfx_3Wa25GHmLlOphNUVxwMjhx73dM"; // USER MUST REPLACE THIS

        // Audio Contexts
        this.inputContext = null;
        this.outputContext = null;
        this.inputAnalyser = null;
        this.outputAnalyser = null;

        // Audio Processing
        this.nextStartTime = 0;
        this.sources = new Set();
        this.sessionPromise = null;

        this.initUI();
    }

    initUI() {
        this.root.innerHTML = ''; // Clear placeholder
        this.root.className = "flex flex-col items-center justify-center space-y-4";

        // Container for Visualizer
        const visualizerContainer = document.createElement('div');
        visualizerContainer.className = "relative group cursor-pointer transition-all duration-300";
        visualizerContainer.onclick = () => this.toggleSession();
        this.root.appendChild(visualizerContainer);

        // Glow Effect
        const glow = document.createElement('div');
        glow.className = "absolute inset-0 bg-emerald-500/20 blur-xl rounded-full opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none";
        visualizerContainer.appendChild(glow);

        // Initialize Visualizer
        this.visualizer = new AudioVisualizer(visualizerContainer);

        // Status Text Overlay
        this.statusOverlay = document.createElement('div');
        this.statusOverlay.className = "absolute inset-0 flex items-center justify-center pointer-events-none";
        this.statusOverlay.innerHTML = `
      <span class="text-[10px] font-mono text-emerald-500 tracking-widest uppercase bg-black/50 px-2 py-1 rounded backdrop-blur-sm border border-emerald-900/50">
        START_PROXY
      </span>
    `;
        visualizerContainer.appendChild(this.statusOverlay);

        // Terminate Button (Hidden initially)
        this.terminateBtn = document.createElement('button');
        this.terminateBtn.className = "text-[10px] text-red-400 hover:text-red-300 tracking-widest uppercase border-b border-red-900/50 hover:border-red-500 transition-all hidden";
        this.terminateBtn.innerText = "TERMINATE_SESSION";
        this.terminateBtn.onclick = () => this.toggleSession();
        this.root.appendChild(this.terminateBtn);
    }

    updateUI() {
        // Update Visualizer State
        this.visualizer.setActive(this.connectionState === ConnectionState.CONNECTED);

        // Update Status Overlay
        if (this.connectionState === ConnectionState.CONNECTED) {
            this.statusOverlay.style.display = 'none';
            this.terminateBtn.classList.remove('hidden');
        } else {
            this.statusOverlay.style.display = 'flex';
            this.terminateBtn.classList.add('hidden');

            const span = this.statusOverlay.querySelector('span');
            if (this.connectionState === ConnectionState.CONNECTING) {
                span.innerText = 'INITIALIZING...';
            } else if (this.connectionState === ConnectionState.ERROR) {
                span.innerText = 'ERROR';
                span.classList.replace('text-emerald-500', 'text-red-500');
                span.classList.replace('border-emerald-900/50', 'border-red-900/50');
            } else {
                span.innerText = 'START_PROXY';
                span.classList.replace('text-red-500', 'text-emerald-500');
                span.classList.replace('border-red-900/50', 'border-emerald-900/50');
            }
        }
    }

    async connect() {
        console.log('Attempting to connect...');
        if (this.connectionState === ConnectionState.CONNECTED || this.connectionState === ConnectionState.CONNECTING) {
            console.log('Already connected or connecting. State:', this.connectionState);
            return;
        }

        if (this.apiKey === "YOUR_API_KEY_HERE") {
            alert("CRITICAL ERROR: API Key missing!\n\nPlease open 'components/ProxyAgent.js' and replace 'YOUR_API_KEY_HERE' with your actual Google GenAI API Key.");
            console.error("API Key is missing. Please update components/ProxyAgent.js");
            return;
        }

        try {
            this.connectionState = ConnectionState.CONNECTING;
            this.updateUI();
            console.log('State set to CONNECTING. Initializing Gemini API...');

            const ai = new GoogleGenAI({ apiKey: this.apiKey });

            console.log('Requesting Microphone Access...');
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            console.log('Microphone Access Granted.');

            this.inputContext = new (window.AudioContext || window.webkitAudioContext)({ sampleRate: 16000 });
            this.outputContext = new (window.AudioContext || window.webkitAudioContext)({ sampleRate: 24000 });

            this.inputAnalyser = this.inputContext.createAnalyser();
            this.outputAnalyser = this.outputContext.createAnalyser();

            this.inputAnalyser.fftSize = 256;
            this.outputAnalyser.fftSize = 256;

            // Link Visualizer to Output Analyser
            this.visualizer.setAnalyser(this.outputAnalyser);

            const config = {
                model: 'gemini-2.5-flash-native-audio-preview-09-2025',
                systemInstruction: PROXY_SYSTEM_INSTRUCTION,
                responseModalities: ['AUDIO'],
                speechConfig: {
                    voiceConfig: { prebuiltVoiceConfig: { voiceName: 'Kore' } }
                }
            };

            console.log('Connecting to Gemini Live API...');
            const sessionPromise = ai.live.connect({
                model: config.model,
                config,
                callbacks: {
                    onopen: () => {
                        console.log('Gemini Live Connection OPENED.');
                        this.connectionState = ConnectionState.CONNECTED;
                        this.updateUI();

                        if (!this.inputContext || !this.inputAnalyser) return;

                        const source = this.inputContext.createMediaStreamSource(stream);
                        const scriptProcessor = this.inputContext.createScriptProcessor(4096, 1, 1);

                        scriptProcessor.onaudioprocess = (e) => {
                            const inputData = e.inputBuffer.getChannelData(0);
                            const pcmBlob = createBlob(inputData);
                            this.sessionPromise.then(session => {
                                session.sendRealtimeInput({ media: pcmBlob });
                            });
                        };

                        source.connect(this.inputAnalyser);
                        this.inputAnalyser.connect(scriptProcessor);
                        scriptProcessor.connect(this.inputContext.destination);
                    },
                    onmessage: async (message) => {
                        // console.log('Received message from Gemini'); // Commented out to avoid spam
                        const base64Audio = message.serverContent?.modelTurn?.parts?.[0]?.inlineData?.data;
                        if (base64Audio && this.outputContext && this.outputAnalyser) {
                            const ctx = this.outputContext;
                            this.nextStartTime = Math.max(this.nextStartTime, ctx.currentTime);

                            const audioBuffer = await decodeAudioData(decode(base64Audio), ctx, 24000);

                            const source = ctx.createBufferSource();
                            source.buffer = audioBuffer;
                            source.connect(this.outputAnalyser);
                            this.outputAnalyser.connect(ctx.destination);

                            source.addEventListener('ended', () => {
                                this.sources.delete(source);
                            });

                            source.start(this.nextStartTime);
                            this.nextStartTime += audioBuffer.duration;
                            this.sources.add(source);
                        }

                        if (message.serverContent?.interrupted) {
                            console.log('Interruption signal received.');
                            this.sources.forEach(src => {
                                try { src.stop(); } catch (e) { }
                            });
                            this.sources.clear();
                            this.nextStartTime = 0;
                        }
                    },
                    onclose: () => {
                        console.log('Gemini Live Connection CLOSED.');
                        this.cleanup();
                    },
                    onerror: (err) => {
                        console.error('Gemini Live Connection ERROR:', err);
                        this.connectionState = ConnectionState.ERROR;
                        this.updateUI();
                        setTimeout(() => this.cleanup(), 2000);
                    }
                }
            });

            this.sessionPromise = sessionPromise;

        } catch (err) {
            console.error('Connection failed:', err);
            this.connectionState = ConnectionState.ERROR;
            this.updateUI();
            setTimeout(() => this.cleanup(), 2000);
        }
    }

    cleanup() {
        console.log('Cleaning up session...');
        if (this.sources) {
            this.sources.forEach(source => {
                try { source.stop(); } catch (e) { /* ignore */ }
            });
            this.sources.clear();
        }
        if (this.inputContext) {
            this.inputContext.close();
            this.inputContext = null;
        }
        if (this.outputContext) {
            this.outputContext.close();
            this.outputContext = null;
        }
        this.connectionState = ConnectionState.DISCONNECTED;
        this.visualizer.setAnalyser(null);
        this.updateUI();
    }

    toggleSession() {
        console.log('Toggle Session clicked.');
        if (this.connectionState === ConnectionState.CONNECTED || this.connectionState === ConnectionState.CONNECTING) {
            this.cleanup();
        } else {
            this.connect();
        }
    }
}

// Initialize the agent
console.log('Vocal Agent script loaded');
const initAgent = () => {
    const root = document.getElementById('vocal-agent-root');
    if (root) {
        console.log('Found root element, initializing VocalAgent');
        new VocalAgent('vocal-agent-root');
    } else {
        console.warn('Root element not found, waiting for DOMContentLoaded');
        document.addEventListener('DOMContentLoaded', () => {
            new VocalAgent('vocal-agent-root');
        });
    }
};

initAgent();

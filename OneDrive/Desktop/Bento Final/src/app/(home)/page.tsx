"use client";
import React from "react";
import Image from "next/image";
import { ProjectForm } from "@/modules/home/ui/components/project-form";
import { ProjectsList } from "@/modules/home/ui/components/projects-list";

const Page = () => {
  return (
    <>
      <style jsx>{`
        @keyframes visibleRainbow {
          0% { background-position: 0% 50%; opacity: 0.8; }
          50% { background-position: 100% 50%; opacity: 1; }
          100% { background-position: 0% 50%; opacity: 0.8; }
        }
        @keyframes backgroundFlow {
          0% { background-position: 0% 0%; }
          50% { background-position: 100% 100%; }
          100% { background-position: 0% 0%; }
        }
        /* Dia-style premium animated background */
        .dia-bg {
          position: absolute;
          inset: 0;
          width: 100vw;
          height: 100vh;
          z-index: 0;
          pointer-events: none;
          overflow: hidden;
        }
        .bento-dia-gradient {
          position: absolute;
          inset: 0;
          background: linear-gradient(180deg, 
            #e0e7ff 0%,
            #c7d2fe 8%,
            #a5b4fc 16%,
            #818cf8 24%,
            #6366f1 32%,
            #fef3c7 40%,
            #fde68a 48%,
            #fcd34d 56%,
            #f59e0b 64%,
            #f97316 72%,
            #fb7185 80%,
            #ec4899 88%,
            #d946ef 96%,
            #a855f7 100%
          );
          background-size: 400% 400%;
          animation: backgroundFlow 20s ease-in-out infinite;
          z-index: 0;
        }
        .flowing-background {
          background-size: 400% 400%;
          animation: backgroundFlow 20s ease-in-out infinite;
        }
        .dia-bg-radial {
          position: absolute;
          border-radius: 50%;
          filter: blur(72px);
          opacity: 0.27;
          z-index: 2;
          pointer-events: none;
        }
        .dia-bg-radial1 {
          width: 600px;
          height: 600px;
          left: -180px;
          top: 10vh;
          background: radial-gradient(circle, #a1c4fd 0%, #fbc2eb 60%, transparent 100%);
        }
        .dia-bg-radial2 {
          width: 500px;
          height: 500px;
          right: -150px;
          bottom: 0;
          background: radial-gradient(circle, #fbc2eb 0%, #e0e7ff 60%, transparent 100%);
        }
        .dia-bg-grid {
          position: absolute;
          inset: 0;
          width: 100vw;
          height: 100vh;
          z-index: 3;
          pointer-events: none;
          opacity: 0.19;
          mix-blend-mode: lighten;
          animation: diaGridFade 16s ease-in-out infinite alternate;
        }
        @keyframes diaGridFade {
          0% { opacity: 0.19; }
          50% { opacity: 0.28; }
          100% { opacity: 0.19; }
        }
        @keyframes lightningFromBottomLeft {
          0% { bottom: -100%; left: -10%; opacity: 0; transform: rotate(-15deg); }
          30% { opacity: 0.8; }
          100% { bottom: 120%; left: -5%; opacity: 0; transform: rotate(-15deg); }
        }
        @keyframes lightningFromBottomRight {
          0% { bottom: -100%; right: -10%; opacity: 0; transform: rotate(15deg); }
          30% { opacity: 0.8; }
          100% { bottom: 120%; right: -5%; opacity: 0; transform: rotate(15deg); }
        }
        .lightning-left {
          position: absolute;
          width: 300px;
          height: 600px;
          background: linear-gradient(45deg, transparent 0%, rgba(255, 107, 107, 0.7) 10%, rgba(78, 205, 196, 0.9) 25%, rgba(69, 183, 209, 1) 40%, rgba(84, 160, 255, 0.9) 60%, rgba(150, 206, 180, 0.7) 80%, transparent 100%);
          filter: blur(18px);
          pointer-events: none;
          z-index: 1;
          bottom: -100%;
          left: -10%;
          opacity: 0;
          transform: rotate(-15deg);
        }
        .lightning-left {
          animation: lightningFromBottomLeft 2.5s cubic-bezier(0.4,0,0.2,1) 1.5s infinite;
        }
        .lightning-right {
          position: absolute;
          width: 300px;
          height: 600px;
          background: linear-gradient(-45deg, transparent 0%, rgba(255, 107, 107, 0.7) 10%, rgba(254, 202, 87, 0.9) 25%, rgba(255, 159, 243, 1) 40%, rgba(168, 85, 247, 0.9) 60%, rgba(236, 72, 153, 0.7) 80%, transparent 100%);
          filter: blur(18px);
          pointer-events: none;
          z-index: 1;
          bottom: -100%;
          right: -10%;
          opacity: 0;
          transform: rotate(15deg);
        }
        .lightning-right {
          animation: lightningFromBottomRight 2.5s cubic-bezier(0.4,0,0.2,1) 1.5s infinite;
        }
        .rainbow-word {
          background: linear-gradient(270deg, #ff6b6b, #feca57, #4ecdc4, #45b7d1, #54a0ff, #a855f7, #ff9ff3, #ec4899, #ff6b6b);
          background-size: 200% 200%;
          background-clip: text;
          -webkit-background-clip: text;
          color: transparent;
          -webkit-text-fill-color: transparent;
          filter: brightness(1.1) drop-shadow(0 1px 8px #fff7);
          text-shadow: 0 1px 8px #fff7, 0 1px 2px #0002;
          font-weight: 400;
          opacity: 1;
          animation: rainbowMove 3s linear 0.5s infinite;
        }
        .headline-glow {
          text-shadow: 0 1px 8px #fff7, 0 1px 2px #0002;
        }
        .subheadline-glow {
          text-shadow: 0 1px 4px #fff5, 0 1px 2px #0001;
          font-weight: 400;
        }
        .headline-glow {
          text-shadow: 0 2px 24px #fff9, 0 1px 2px #0003;
        }
        .subheadline-glow {
          text-shadow: 0 1px 8px #fff6, 0 1px 2px #0002;
          font-weight: 600;
        }
        @keyframes rainbowMove {
          0% { background-position: 0% 50%; }
          50% { background-position: 100% 50%; }
          100% { background-position: 0% 50%; }
        }
        .dia-button {
          display: inline-block;
          padding: 0.875rem 2.5rem;
          font-size: 1.25rem;
          font-family: inherit;
          font-weight: 500;
          color: #212121;
          background: linear-gradient(90deg, #f8fafc 0%, #e0e7ff 50%, #f8fafc 100%);
          border-radius: 9999px;
          box-shadow: 0 2px 24px 0 #b7c1e633, 0 1.5px 4px #fff7;
          border: none;
          outline: none;
          transition: background 0.3s cubic-bezier(.4,0,.2,1), box-shadow 0.2s, color 0.2s;
          text-decoration: none;
          cursor: pointer;
          letter-spacing: 0.01em;
        }
        .dia-button--primary {
          background: linear-gradient(90deg, #e0e7ff 0%, #f8fafc 100%);
          color: #111;
        }
        .dia-button--secondary {
          background: linear-gradient(90deg, #f8fafc 0%, #e0e7ff 100%);
          color: #333;
        }
        .dia-button:hover, .dia-button:focus {
          background: linear-gradient(90deg, #e0e7ff 0%, #f8fafc 100%);
          color: #111;
          box-shadow: 0 4px 32px 0 #b7c1e655, 0 2px 8px #fff7;
        }
      `}</style>
      <div className="min-h-screen relative overflow-hidden">
        {/* Animated Dia-style premium background */}
        {/* Animated Dia-style premium background: ONLY the correct gradient layer, plus overlays */}
        <div className="bento-dia-gradient flowing-background" />
        {/* Layer 2: blurred radial overlays */}
        <div className="dia-bg-radial dia-bg-radial1" />
        <div className="dia-bg-radial dia-bg-radial2" />
        {/* Layer 3: animated grid overlay */}
        <svg className="dia-bg-grid" width="100%" height="100%" viewBox="0 0 1920 1080" fill="none" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
          <defs>
            <pattern id="grid" width="64" height="64" patternUnits="userSpaceOnUse">
              <path d="M 64 0 L 0 0 0 64" fill="none" stroke="#fff" strokeWidth="0.5" opacity="0.09" />
            </pattern>
          </defs>
          <rect width="100%" height="100%" fill="url(#grid)" />
        </svg>
        {/* Lightning animation - Dia sequence */}
        <div className="lightning-left" />
        <div className="lightning-right" />
        <div className="relative z-10 flex flex-col max-w-5xl mx-auto w-full">
          {/* Logo */}
          <div className="flex flex-col items-center pt-16" />
          {/* Animated headline */}
          <h1 className="text-[clamp(2.5rem,7vw,5rem)] font-extralight text-black mb-8 text-center leading-tight tracking-wide hero-headline">
            <span className="rainbow-word">Build</span> with AI magic
          </h1>

          {/* Not a Beta Builder row */}
          <div className="flex justify-center items-center mb-10 gap-2 text-base text-black/70">
            <span>Not a Beta Builder?</span>
            <a href="#" className="underline font-medium hover:text-black">Join the builders →</a>
          </div>

          {/* ProjectForm and ProjectsList remain as before */}
          <section className="space-y-6 py-8">
            <div className="max-w-3xl mx-auto w-full">
              <ProjectForm />
            </div>
          </section>
          <ProjectsList />
        </div>
      </div>
    </>
  );
};

export default Page;

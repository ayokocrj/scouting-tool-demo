'use client';

import React, { useState } from 'react';
import { TopBar } from '@/components/TopBar';
import { SectionHeader } from '@/components/SectionHeader';
import { ScraperWidget } from '@/components/ScraperWidget';
import { ProfileCard } from '@/components/ProfileCard';
import { Modal } from '@/components/Modal';
import { Profile } from '@/types';

// --- Mock Data ---
const MOCK_PROFILES: Profile[] = [
  {
    id: 1,
    name: "Aisha Kapoor",
    role: "Technical Founder",
    location: "London, UK",
    lastSeen: "2 hours ago",
    intro: "I built and open-sourced a transformer library that powers 12k+ AI apps.",
    about: "I'm a researcher turned builder. I spent 4 years at DeepMind working on RLHF alignment. I realized that the best models are useless without good developer experience, so I built 'TransformerX' on weekends. It blew up.",
    background: {
      education: "Imperial College London - PhD in NLP, 2021",
      employment: "Research Scientist - DeepMind (Alignment Team)",
      achievement: "Built a library used by 12k+ devs."
    },
    proof: [
      { type: "GitHub", title: "github.com/aisha/transformer-x", stars: "12.4k" },
      { type: "Paper", title: "NeurIPS 2023: Alignment in...", citations: "45" }
    ],
    lookingFor: {
      location: "London (or willing to relocate)",
      timeline: "Ready to start immediately",
      role: "I want a co-founder who can handle GTM and Enterprise Sales while I build."
    },
    interests: ["Artificial Intelligence", "Developer Tools", "Open Source", "Deep Tech", "B2B"],
    sharedInterests: ["Artificial Intelligence", "B2B"],
    badges: ["Imperial PhD", "Ex-DeepMind", "Top 1% GitHub"],
    matchScore: 98,
    cohortFit: "London W25"
  },
  {
    id: 2,
    name: "Lukas Müller",
    role: "Robotics Engineer",
    location: "Zurich, CH",
    lastSeen: "1 day ago",
    intro: "Managed the full teardown and rebuild of a drone fleet in the Alps.",
    about: "Restless builder solving last-mile logistics. I love hardware that moves. My last startup failed because we couldn't handle regulation, not because the tech didn't work.",
    background: {
      education: "ETH Zurich - MSc Robotics, 2020",
      employment: "Founder - AlpineDrone (Acqui-hired)",
      achievement: "Grant Winner from European Space Agency."
    },
    proof: [
      { type: "Demo", title: "vimeo.com/alpine-drone-demo", views: "2.1k" },
      { type: "Patent", title: "EP304: Propeller Design...", status: "Granted" }
    ],
    lookingFor: {
      location: "Europe",
      timeline: "Exploring ideas (3 months)",
      role: "Looking for an operational beast who loves navigating bureaucracy."
    },
    interests: ["Robotics", "Hardware", "Logistics", "Defense", "GovTech"],
    sharedInterests: ["Hardware", "Logistics"],
    badges: ["ETH Zurich", "Grant Winner", "Serial Builder"],
    matchScore: 94,
    cohortFit: "Berlin S25"
  },
  {
    id: 3,
    name: "Elena Rossini",
    role: "System Architect",
    location: "Berlin, DE",
    lastSeen: "Just now",
    intro: "Scaled data infrastructure at two unicorns. Bored of big tech.",
    about: "I've seen how broken data pipes are at scale. I want to build the 'Stripe for Data Compliance'. I have the technical roadmap, just need a partner.",
    background: {
      education: "TU Munich - Computer Science, 2019",
      employment: "Staff Engineer - Palantir",
      achievement: "Scaled infra to 100M+ reqs/day."
    },
    proof: [
      { type: "Blog", title: "Scaling Kafka at Palantir", reads: "50k" },
      { type: "Open Source", title: "Contributor to Apache Flink", commits: "120" }
    ],
    lookingFor: {
      location: "Berlin / Remote",
      timeline: "Ready now",
      role: "Commercial co-founder with a strong network in Fintech."
    },
    interests: ["Big Data", "Enterprise", "Infrastructure", "Fintech", "SaaS"],
    sharedInterests: ["Big Data", "Fintech"],
    badges: ["TU Munich", "Ex-Palantir", "Operator"],
    matchScore: 92,
    cohortFit: "London W25"
  }
];

export default function Home() {
  const [profiles, setProfiles] = useState<Profile[]>([]);
  const [isScanning, setIsScanning] = useState(false);
  const [selectedProfile, setSelectedProfile] = useState<Profile | null>(null);
  const [logs, setLogs] = useState<string[]>([]);

  const handleScan = async () => {
    setIsScanning(true);
    setProfiles([]);
    setLogs(["Initializing pipeline..."]);

    try {
      // 1. Start the scan
      const response = await fetch('/api/scan', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sector: 'AI' }) // Default sector
      });

      const data = await response.json();

      if (!data.success) {
        console.error("Scan failed to start:", data.error);
        setIsScanning(false);
        setLogs(prev => [...prev, `Error: ${data.error}`]);
        alert("Failed to start scan. Please check your API Token.");
        return;
      }

      // const runId = data.runId; // runId is no longer used in the polling request
      console.log("Pipeline started");

      // 2. Poll for results
      const pollInterval = setInterval(async () => {
        const statusRes = await fetch(`/api/scan/status`);
        const statusData = await statusRes.json();

        // Update logs
        if (statusData.logs) {
          console.log("Received logs:", statusData.logs);
          setLogs(statusData.logs);
        }

        console.log("Pipeline status:", statusData.status);

        if (statusData.status === 'COMPLETED') {
          clearInterval(pollInterval);
          setProfiles(statusData.data);
          setIsScanning(false);
        } else if (statusData.status === 'FAILED') {
          clearInterval(pollInterval);
          setIsScanning(false);
          alert("Pipeline failed. Check logs.");
        }
        // If RUNNING, continue polling
      }, 1000);

    } catch (error) {
      console.error("Error during scan:", error);
      setIsScanning(false);
      setLogs(prev => [...prev, "Critical error occurred."]);
      alert("An error occurred. Check console.");
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <TopBar />

      <main className="flex-grow container mx-auto px-4 md:px-6 py-12 max-w-7xl">

        {/* Hero / Scraper Section */}
        <div className="mb-20">
          <ScraperWidget isScanning={isScanning} onScan={handleScan} logs={logs} />
        </div>

        {/* Results Section */}
        {profiles.length > 0 && (
          <div className="animate-enter">
            <div className="flex flex-col md:flex-row justify-between items-end mb-12 border-b-4 border-[#1a1a1a] pb-4">
              <SectionHeader title="FOUND," highlight="DON'T FOLLOW" />
              <div className="mb-4 text-right">
                <div className="font-mono-code text-xs uppercase tracking-widest text-gray-500 mb-1">Matches Found</div>
                <div className="text-6xl font-serif-display text-[#5400FF] leading-none">0{profiles.length}</div>
              </div>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              {profiles.map((profile) => (
                <div key={profile.id} className="min-h-[400px]">
                  <ProfileCard profile={profile} onClick={setSelectedProfile} />
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Empty State / Initial Promo */}
        {profiles.length === 0 && !isScanning && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-12 items-center opacity-60">
            <div>
              <div className="text-[#FF5500] font-bold text-xl mb-4 font-mono-code">\ \ START YOUR JOURNEY</div>
              <h2 className="text-4xl md:text-5xl font-serif-display text-[#1a1a1a] mb-6">
                Build the most important company of your life.
              </h2>
              <p className="text-lg mb-8 font-light">
                You might have an early idea, or be testing a cofounder. You might have nothing. What we’re most interested in is you and your potential.
              </p>
            </div>
            <div className="h-64 bg-[#e3ebeb] border-4 border-[#1a1a1a] sharp-edge flex items-center justify-center shadow-[10px_10px_0px_#1a1a1a]">
              <span className="font-mono-code text-gray-400">[ AWAITING_INPUT ]</span>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-[#1a1a1a] text-white py-12 px-6 mt-auto sharp-edge border-t-8 border-[#5400FF]">
        <div className="container mx-auto max-w-7xl flex flex-col md:flex-row justify-between items-center">
          <div className="font-serif-display text-4xl mb-4 md:mb-0">EF</div>
          <div className="font-mono-code text-xs tracking-widest text-gray-500">
            LONDON \ PARIS \ BERLIN \ BANGALORE
          </div>
        </div>
      </footer>

      {/* Modal */}
      {selectedProfile && <Modal profile={selectedProfile} onClose={() => setSelectedProfile(null)} />}
    </div>
  );
}

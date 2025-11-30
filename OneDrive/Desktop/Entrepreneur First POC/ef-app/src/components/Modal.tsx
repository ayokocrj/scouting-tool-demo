import React, { useState } from 'react';
import { X, Check, Brain, Rocket, Globe, Github, Linkedin, FileText } from 'lucide-react';
import { Profile } from '../types';

interface ModalProps {
    profile: Profile;
    onClose: () => void;
}

export const Modal = ({ profile, onClose }: ModalProps) => {
    const [activeTab, setActiveTab] = useState<'invite' | 'assess'>('invite');

    return (
        <div className="fixed inset-0 z-[100] flex items-center justify-center p-4 bg-[rgba(29,0,64,0.9)] backdrop-blur-sm animate-enter" onClick={onClose}>
            <div className="bg-[rgb(223,234,234)] w-full max-w-4xl max-h-[90vh] overflow-y-auto sharp-edge border-4 border-[rgb(29,0,64)] shadow-[20px_20px_0px_rgb(255,116,72)] flex flex-col md:flex-row" onClick={e => e.stopPropagation()}>

                {/* Left Column: Profile Details */}
                <div className="md:w-2/3 p-8 border-r-4 border-[rgb(29,0,64)]">
                    <div className="flex justify-between items-start mb-8">
                        <div>
                            <div className="flex gap-2 mb-4">
                                {profile.badges.map((badge, i) => (
                                    <span key={i} className="bg-[rgb(29,0,64)] text-[rgb(223,234,234)] text-[10px] font-bold px-2 py-1 uppercase tracking-wider font-sans-display">
                                        {badge}
                                    </span>
                                ))}
                            </div>
                            <h2 className="font-serif-main text-[48px] leading-none mb-2 text-[rgb(29,0,64)] tracking-tight">
                                {profile.name}
                            </h2>
                            <p className="text-[21px] font-sans-display text-[rgb(255,116,72)] uppercase tracking-widest mb-6">
                                {profile.role} // {profile.location}
                            </p>
                        </div>
                        <button onClick={onClose} className="p-2 hover:bg-[rgb(29,0,64)] hover:text-white transition-colors border-2 border-[rgb(29,0,64)]">
                            <X size={24} />
                        </button>
                    </div>

                    <div className="mb-8">
                        <h3 className="font-sans-display text-sm font-bold uppercase tracking-widest mb-4 border-b-2 border-[rgb(29,0,64)] pb-2 text-[rgb(29,0,64)]">
                            Founder Thesis
                        </h3>
                        <p className="text-[21px] leading-relaxed font-serif-main text-[rgb(29,0,64)]">
                            {profile.about}
                        </p>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
                        <div>
                            <h3 className="font-sans-display text-sm font-bold uppercase tracking-widest mb-4 border-b-2 border-[rgb(29,0,64)] pb-2 text-[rgb(29,0,64)]">
                                Proof of Work
                            </h3>
                            <ul className="space-y-3">
                                {profile.proof.map((item, i) => (
                                    <li key={i} className="flex items-center gap-3 text-sm font-mono-code border-l-2 border-[rgb(255,116,72)] pl-3 bg-white p-2">
                                        {item.type === 'GitHub' && <Github size={16} />}
                                        {item.type === 'Paper' && <FileText size={16} />}
                                        {item.type === 'Demo' && <Rocket size={16} />}
                                        {item.type === 'Blog' && <Globe size={16} />}
                                        <span className="font-bold">{item.title}</span>
                                        <span className="opacity-50 ml-auto">{item.stars || item.citations || item.views || item.reads}</span>
                                    </li>
                                ))}
                            </ul>
                        </div>
                        <div>
                            <h3 className="font-sans-display text-sm font-bold uppercase tracking-widest mb-4 border-b-2 border-[rgb(29,0,64)] pb-2 text-[rgb(29,0,64)]">
                                Background
                            </h3>
                            <div className="space-y-4 text-sm font-sans-display text-[rgb(29,0,64)]">
                                <div>
                                    <div className="font-bold opacity-50 text-xs uppercase">Education</div>
                                    <div>{profile.background.education}</div>
                                </div>
                                <div>
                                    <div className="font-bold opacity-50 text-xs uppercase">Employment</div>
                                    <div>{profile.background.employment}</div>
                                </div>
                                <div>
                                    <div className="font-bold opacity-50 text-xs uppercase">Key Achievement</div>
                                    <div className="text-[rgb(255,116,72)] font-bold">{profile.background.achievement}</div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Right Column: Action */}
                <div className="md:w-1/3 bg-white flex flex-col">
                    <div className="flex border-b-4 border-[rgb(29,0,64)]">
                        <button
                            className={`flex-1 py-4 font-bold uppercase tracking-widest text-xs font-sans-display ${activeTab === 'invite' ? 'bg-[rgb(255,116,72)] text-white' : 'hover:bg-gray-100 text-[rgb(29,0,64)]'}`}
                            onClick={() => setActiveTab('invite')}
                        >
                            Invite
                        </button>
                        <button
                            className={`flex-1 py-4 font-bold uppercase tracking-widest text-xs font-sans-display ${activeTab === 'assess' ? 'bg-[rgb(29,0,64)] text-white' : 'hover:bg-gray-100 text-[rgb(29,0,64)]'}`}
                            onClick={() => setActiveTab('assess')}
                        >
                            Assess
                        </button>
                    </div>

                    <div className="p-8 flex-grow flex flex-col">
                        {activeTab === 'invite' ? (
                            <div className="space-y-6">
                                <div className="bg-[rgb(223,234,234)] p-4 border-l-4 border-[rgb(29,0,64)]">
                                    <h4 className="font-bold text-sm uppercase mb-2 font-sans-display text-[rgb(29,0,64)]">Match Score: {profile.matchScore}%</h4>
                                    <p className="text-xs opacity-70 font-mono-code text-[rgb(29,0,64)]">
                                        Based on your interest in {profile.sharedInterests.join(', ')}.
                                    </p>
                                </div>

                                <div className="space-y-4">
                                    <label className="block text-xs font-bold uppercase tracking-widest text-[rgb(29,0,64)]">Message Template</label>
                                    <textarea
                                        className="w-full h-32 p-3 text-sm border-2 border-[rgb(29,0,64)] sharp-edge focus:outline-none focus:border-[rgb(255,116,72)] font-serif-main bg-white text-[rgb(29,0,64)]"
                                        defaultValue={`Hi ${profile.name.split(' ')[0]},\n\nI saw your work on ${profile.proof[0].title} and was impressed. I'm building something in ${profile.interests[0]} and think we should talk.\n\nBest,\n[Your Name]`}
                                    />
                                </div>

                                <button className="w-full bg-[rgb(29,0,64)] text-white py-4 font-bold uppercase tracking-widest hover:bg-[rgb(255,116,72)] transition-colors sharp-edge mt-auto border-2 border-[rgb(29,0,64)] font-sans-display">
                                    Send Invite
                                </button>
                            </div>
                        ) : (
                            <div className="space-y-6">
                                <div className="space-y-4">
                                    <div className="flex items-center justify-between p-3 border-2 border-[rgb(29,0,64)] bg-[rgb(223,234,234)]">
                                        <span className="font-bold text-sm uppercase font-sans-display text-[rgb(29,0,64)]">Technical Ability</span>
                                        <div className="flex gap-1">
                                            {[1, 2, 3, 4, 5].map(n => <div key={n} className={`w-2 h-8 ${n <= 4 ? 'bg-[rgb(255,116,72)]' : 'bg-gray-300'}`}></div>)}
                                        </div>
                                    </div>
                                    <div className="flex items-center justify-between p-3 border-2 border-[rgb(29,0,64)] bg-[rgb(223,234,234)]">
                                        <span className="font-bold text-sm uppercase font-sans-display text-[rgb(29,0,64)]">Commercial Sense</span>
                                        <div className="flex gap-1">
                                            {[1, 2, 3, 4, 5].map(n => <div key={n} className={`w-2 h-8 ${n <= 3 ? 'bg-[rgb(255,116,72)]' : 'bg-gray-300'}`}></div>)}
                                        </div>
                                    </div>
                                </div>
                                <div className="p-4 bg-[rgb(29,0,64)] text-white text-xs font-mono-code">
                                    &gt; AI ANALYSIS: <br />
                                    &gt; Strong technical signal from GitHub.<br />
                                    &gt; Commercial experience limited but shows potential via previous founder role.
                                </div>
                            </div>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

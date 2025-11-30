import React from 'react';
import { Clock, MapPin } from 'lucide-react';
import { Profile } from '../types';

interface ProfileCardProps {
    profile: Profile;
    onClick: (profile: Profile) => void;
}

export const ProfileCard = ({ profile, onClick }: ProfileCardProps) => (
    <div
        onClick={() => onClick(profile)}
        className="bg-[rgb(223,234,234)] border-2 border-[rgb(29,0,64)] p-6 cursor-pointer group hover:-translate-y-1 hover:translate-x-1 hover:shadow-[8px_8px_0px_#5400FF] transition-all duration-150 sharp-edge h-full flex flex-col relative"
    >
        <div className="absolute top-0 right-0 w-4 h-4 bg-[#5400FF] opacity-0 group-hover:opacity-100 transition-opacity"></div>
        <div className="flex justify-between items-start mb-4">
            <span className="bg-white text-[#5400FF] text-xs font-bold px-2 py-1 uppercase tracking-wider inline-block border border-[#5400FF] font-sans-display">
                {profile.role}
            </span>
            <span className="text-[10px] font-sans-display text-[rgb(29,0,64)] flex items-center gap-1 opacity-60">
                <Clock size={10} /> {profile.lastSeen}
            </span>
        </div>

        <h3 className="font-serif-main text-[31px] text-[rgb(29,0,64)] leading-tight mb-2 group-hover:text-[#5400FF] transition-colors tracking-[-0.03em]">
            {profile.name}
        </h3>
        <div className="flex items-center gap-2 text-xs font-sans-display text-[rgb(29,0,64)] uppercase mb-6 opacity-70">
            <MapPin size={12} /> {profile.location}
        </div>

        <p className="text-[21px] leading-snug font-sans-display text-[rgb(29,0,64)] mb-6 flex-grow border-l-4 border-[rgb(255,116,72)] pl-4">
            "{profile.intro}"
        </p>

        <div className="border-t-2 border-[rgb(29,0,64)] pt-4 mt-auto">
            <div className="flex flex-wrap gap-2">
                {profile.badges.map((b, i) => (
                    <span key={i} className="text-[10px] font-bold uppercase tracking-wider bg-[rgb(29,0,64)] text-[rgb(223,234,234)] px-2 py-1 font-sans-display">
                        {b}
                    </span>
                ))}
            </div>
        </div>
    </div>
);

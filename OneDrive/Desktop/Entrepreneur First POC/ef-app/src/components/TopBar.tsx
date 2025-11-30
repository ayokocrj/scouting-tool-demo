import React from 'react';

export const TopBar = () => (
    <div className="bg-[#5400FF] text-[rgb(223,234,234)] px-6 py-4 flex justify-between items-center sticky top-0 z-50 sharp-edge border-b-4 border-[rgb(29,0,64)]">
        <div className="font-sans-display text-xs tracking-widest">[START]</div>
        <div className="font-sans-display font-bold tracking-tighter text-lg md:text-xl uppercase flex items-center gap-2">
            <span className="w-4 h-4 bg-[rgb(255,116,72)] inline-block"></span>
            <span className="tracking-[-0.05em]">Entrepreneur First</span>
            <span className="hidden md:inline-block text-[10px] bg-[rgb(29,0,64)] text-[rgb(223,234,234)] px-1 py-0.5 ml-2 font-mono-code tracking-widest">INTERNAL_BETA</span>
        </div>
        <div className="font-sans-display text-xs tracking-widest cursor-pointer hover:text-[rgb(255,116,72)] transition-colors">[MENU]</div>
    </div>
);

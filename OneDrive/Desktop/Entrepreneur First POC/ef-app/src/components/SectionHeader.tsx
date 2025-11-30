import React from 'react';

interface SectionHeaderProps {
    title: string;
    highlight: string;
}

export const SectionHeader = ({ title, highlight }: SectionHeaderProps) => (
    <div className="mb-8">
        <h2 className="font-serif-main text-[90px] md:text-[100px] text-[rgb(29,0,64)] leading-[0.9] tracking-[-0.04em]">
            {title} <br />
            <span className="text-[rgb(255,116,72)] italic bg-[rgb(29,0,64)] px-2 text-[rgb(223,234,234)] font-serif-main">{highlight}</span>
        </h2>
    </div>
);

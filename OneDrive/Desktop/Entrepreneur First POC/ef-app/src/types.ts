export interface Profile {
    id: number;
    name: string;
    role: string;
    location: string;
    lastSeen: string;
    intro: string;
    about: string;
    background: {
        education: string;
        employment: string;
        achievement: string;
    };
    proof: {
        type: string;
        title: string;
        stars?: string;
        citations?: string;
        views?: string;
        status?: string;
        reads?: string;
        commits?: string;
    }[];
    lookingFor: {
        location: string;
        timeline: string;
        role: string;
    };
    interests: string[];
    sharedInterests: string[];
    badges: string[];
    matchScore: number;
    cohortFit: string;
}

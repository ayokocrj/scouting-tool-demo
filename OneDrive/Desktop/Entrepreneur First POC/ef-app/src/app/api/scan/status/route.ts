import { NextResponse } from 'next/server';
import { pipelineManager } from '@/lib/pipeline';

export async function GET(request: Request) {
    // We don't need runId anymore as we use the singleton manager for this POC
    const state = pipelineManager.getState();

    return NextResponse.json({
        status: state.status,
        step: state.step,
        logs: state.logs,
        data: state.profiles
    });
}

"use client";

import { z } from "zod";
import { toast } from "sonner";
import { useState } from "react";
import { useClerk } from "@clerk/nextjs";
import { useForm } from "react-hook-form";
import { useRouter } from "next/navigation";
import { zodResolver } from "@hookform/resolvers/zod";
import TextareaAutosize from "react-textarea-autosize";
import { ArrowUpIcon, Loader2Icon } from "lucide-react";
import { useMutation, useQueryClient } from "@tanstack/react-query";

import { cn } from "@/lib/utils";
import { useTRPC } from "@/trpc/client";
import { Button } from "@/components/ui/button";
import { Form, FormField } from "@/components/ui/form";

import { PROJECT_TEMPLATES } from "../../constants";

const formSchema = z.object({
  value: z.string()
    .min(1, { message: "Value is required" })
    .max(10000, { message: "Value is too long" }),
})

export const ProjectForm = () => {
  const router = useRouter();
  const trpc = useTRPC();
  const clerk = useClerk();
  const queryClient = useQueryClient();
  const form = useForm<z.infer<typeof formSchema>>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      value: "",
    },
  });
  
  const createProject = useMutation(trpc.projects.create.mutationOptions({
    onSuccess: (data) => {
      queryClient.invalidateQueries(
        trpc.projects.getMany.queryOptions(),
      );
      queryClient.invalidateQueries(
        trpc.usage.status.queryOptions(),
      );
      router.push(`/projects/${data.id}`);
    },
    onError: (error) => {
      toast.error(error.message);
      
      if (error.data?.code === "UNAUTHORIZED") {
        clerk.openSignIn();
      }

      if (error.data?.code === "TOO_MANY_REQUESTS") {
        router.push("/pricing");
      }
    },
  }));
  
  const onSubmit = async (values: z.infer<typeof formSchema>) => {
    await createProject.mutateAsync({
      value: values.value,
    });
  };

  const onSelect = (value: string) => {
    form.setValue("value", value, {
      shouldDirty: true,
      shouldValidate: true,
      shouldTouch: true,
    });
  };
  
  const [isFocused, setIsFocused] = useState(false);
  const isPending = createProject.isPending;
  const isButtonDisabled = isPending || !form.formState.isValid;

  return (
    <Form {...form}>
      <section className="space-y-6">
        <form
          onSubmit={form.handleSubmit(onSubmit)}
          className={cn(
            "relative p-[2px] rounded-2xl transition-all overflow-visible",
            isFocused ? "prompt-bar-focused" : "prompt-bar-default"
          )}
        >
          <div className="rounded-2xl bg-white/75 dark:bg-sidebar/80 transition-all px-4 pt-1 pb-2 prompt-bar-inner" style={{backdropFilter:'blur(8px)',WebkitBackdropFilter:'blur(8px)'}}>
            <FormField
              control={form.control}
              name="value"
              render={({ field }) => (
                <TextareaAutosize
                  {...field}
                  disabled={isPending}
                  onFocus={() => setIsFocused(true)}
                  onBlur={() => setIsFocused(false)}
                  minRows={2}
                  maxRows={8}
                  className="pt-3 resize-none border-none w-full outline-none bg-transparent prompt-bar-textarea text-black placeholder:text-neutral-400"
                  placeholder="What would you like to build?"
                  onKeyDown={(e) => {
                    if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
                      e.preventDefault();
                      form.handleSubmit(onSubmit)(e);
                    }
                  }}
                />
              )}
            />
          </div>
          <style jsx>{`
            @keyframes borderFlow {
              0% { background-position: 0% 50%; }
              50% { background-position: 100% 50%; }
              100% { background-position: 0% 50%; }
            }
            .prompt-bar-default {
              border: 2.5px solid transparent;
              background: linear-gradient(90deg, #f5f6fa 0%, #e0e7ff 100%) border-box;
              box-shadow: 0 2px 12px 0 #b7c1e611, 0 1.5px 4px #fff5;
            }
            .prompt-bar-focused {
              border: 2.5px solid transparent;
              background:
                linear-gradient(90deg, #a1c4fd 0%, #c2e9fb 50%, #fbc2eb 100%) border-box,
                linear-gradient(90deg, #f5f6fa 0%, #e0e7ff 100%) padding-box;
              animation: borderFlow 3.5s linear infinite;
              box-shadow: 0 6px 28px 0 #b7c1e633, 0 2.5px 8px #e0e7ff44, 0 0 0 6px #e0e7ff33;
            }
            .prompt-bar-inner {
              transition: background 0.25s, box-shadow 0.25s;
              background: rgba(255,255,255,0.82);
              box-shadow: 0 1.5px 8px #e0e7ff22;
            }
            .prompt-bar-textarea {
              font-size: 1.08rem;
              font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', sans-serif;
              font-weight: 400;
              color: #18181b;
              background: transparent;
              transition: color 0.2s, background 0.2s;
              letter-spacing: 0.01em;
            }
            .prompt-bar-textarea::placeholder {
              color: #888;
              opacity: 0.72;
              font-weight: 400;
              letter-spacing: 0.01em;
            }
          `}</style>
          <div className="flex gap-x-2 items-end justify-between pt-2">
            <div className="text-[10px] text-muted-foreground font-mono">
              <kbd className="ml-auto pointer-events-none inline-flex h-5 select-none items-center gap-1 rounded border bg-muted px-1.5 font-mono text-[10px] font-medium text-muted-foreground">
                <span>&#8984;</span>Enter
              </kbd>
              &nbsp;to submit
            </div>
            <Button
  disabled={isButtonDisabled}
  className={cn(
    "size-8 rounded-full bg-black text-white shadow-lg hover:bg-[#232323] transition-colors border border-black focus:ring-2 focus:ring-offset-2 focus:ring-black",
    isButtonDisabled && "bg-muted-foreground border-muted-foreground text-white opacity-60 hover:bg-muted-foreground"
  )}
>
  {isPending ? (
    <Loader2Icon className="size-4 animate-spin text-white" />
  ) : (
    <ArrowUpIcon color="#fff" />
  )}
</Button>
          </div>
        </form>
        <div className="flex flex-wrap justify-center gap-2 hidden md:flex max-w-3xl">
          {PROJECT_TEMPLATES.map((template) => (
            <button
              key={template.title}
              type="button"
              className="dia-button"
              onClick={() => onSelect(template.prompt)}
              aria-label={template.title}
            >
              <span className="dia-emoji">{template.emoji}</span>
              <span>{template.title}</span>
            </button>
          ))}
        </div>
      </section>
    </Form>
  );
};

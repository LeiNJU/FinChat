import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useTranslation } from "react-i18next";

import { ThreadComposer } from "@/components/thread/ThreadComposer";
import { ThreadHeader } from "@/components/thread/ThreadHeader";
import { StreamErrorNotice } from "@/components/thread/StreamErrorNotice";
import { ThreadViewport } from "@/components/thread/ThreadViewport";
import { useNanobotStream } from "@/hooks/useNanobotStream";
import { useSessionHistory } from "@/hooks/useSessions";
import type { ChatSummary, UIMessage } from "@/lib/types";
import { useClient } from "@/providers/ClientProvider";

interface ThreadShellProps {
  session: ChatSummary | null;
  title: string;
  onToggleSidebar: () => void;
  onGoHome: () => void;
  onNewChat: () => Promise<string | null>;
  hideSidebarToggleOnDesktop?: boolean;
}

function toModelBadgeLabel(modelName: string | null): string | null {
  if (!modelName) return null;
  const trimmed = modelName.trim();
  if (!trimmed) return null;
  const leaf = trimmed.split("/").pop() ?? trimmed;
  return leaf || trimmed;
}

export function ThreadShell({
  session,
  title,
  onToggleSidebar,
  onGoHome,
  onNewChat,
  hideSidebarToggleOnDesktop = false,
}: ThreadShellProps) {
  const { t } = useTranslation();
  const chatId = session?.chatId ?? null;
  const historyKey = session?.key ?? null;
  const { messages: historical, loading } = useSessionHistory(historyKey);
  const { client, modelName } = useClient();
  const [booting, setBooting] = useState(false);
  const pendingFirstRef = useRef<string | null>(null);
  const messageCacheRef = useRef<Map<string, UIMessage[]>>(new Map());

  const initial = useMemo(() => {
    if (!chatId) return historical;
    return messageCacheRef.current.get(chatId) ?? historical;
  }, [chatId, historical]);
  const {
    messages,
    isStreaming,
    send,
    setMessages,
    streamError,
    dismissStreamError,
  } = useNanobotStream(chatId, initial);
  const showHeroComposer = messages.length === 0 && !loading;

  useEffect(() => {
    if (!chatId || loading) return;
    const cached = messageCacheRef.current.get(chatId);
    // When the user switches away and back, keep the local in-memory thread
    // state (including not-yet-persisted messages) instead of replacing it with
    // whatever the history endpoint currently knows about.
    setMessages(cached && cached.length > 0 ? cached : historical);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [loading, chatId, historical]);

  useEffect(() => {
    if (chatId) return;
    setMessages(historical);
  }, [chatId, historical, setMessages]);

  useEffect(() => {
    if (!chatId) return;
    messageCacheRef.current.set(chatId, messages);
  }, [chatId, messages]);

  useEffect(() => {
    if (!chatId) return;
    const pending = pendingFirstRef.current;
    if (!pending) return;
    pendingFirstRef.current = null;
    client.sendMessage(chatId, pending);
    setMessages((prev) => [
      ...prev,
      {
        id: crypto.randomUUID(),
        role: "user",
        content: pending,
        createdAt: Date.now(),
      },
    ]);
    setBooting(false);
  }, [chatId, client, setMessages]);

  const handleWelcomeSend = useCallback(
    async (content: string) => {
      if (booting) return;
      setBooting(true);
      pendingFirstRef.current = content;
      const newId = await onNewChat();
      if (!newId) {
        pendingFirstRef.current = null;
        setBooting(false);
      }
    },
    [booting, onNewChat],
  );

  const quickQuestions = [
    { icon: "📊", label: "分析上证指数近期走势", query: "请帮我分析一下上证指数最近一个月的走势，包括关键支撑位和阻力位。" },
    { icon: "🛡️", label: "评估组合风险敞口", query: "帮我分析一下当前投资组合的风险敞口，特别是科技股集中度风险。" },
    { icon: "📈", label: "查询贵州茅台行情", query: "查询贵州茅台（600519.SH）的最近行情数据，并分析其当前估值水平。" },
    { icon: "🔄", label: "制定再平衡策略", query: "市场出现科技股回调，请帮我制定投资组合再平衡策略来降低风险。" },
  ];

  const handleQuickQuestion = useCallback(
    (query: string) => {
      if (session) {
        send(query);
      } else {
        void handleWelcomeSend(query);
      }
    },
    [session, send, handleWelcomeSend],
  );

  const emptyState = loading ? (
    <div className="flex h-full items-center justify-center text-sm text-muted-foreground">
      {t("thread.loadingConversation")}
    </div>
  ) : (
    <div className="flex w-full max-w-[42rem] flex-col gap-5 text-left animate-in fade-in-0 slide-in-from-bottom-2 duration-500">
      <div className="flex flex-col items-center gap-3">
        <img
          src="/brand/finchat_icon.png"
          alt=""
          aria-hidden
          draggable={false}
          className="h-12 w-12 rounded-xl opacity-90"
        />
        <div className="text-center">
          <h2 className="text-lg font-semibold text-foreground/90">FinChat</h2>
          <p className="mt-1 text-[13px] leading-6 text-muted-foreground">
            {t("thread.empty.description")}
          </p>
        </div>
      </div>
      <div className="grid grid-cols-2 gap-2.5">
        {quickQuestions.map((q) => (
          <button
            key={q.label}
            type="button"
            onClick={() => handleQuickQuestion(q.query)}
            className="flex items-start gap-2.5 rounded-xl border border-border/60 bg-card/50 px-3.5 py-3 text-left text-[12.5px] leading-5 text-muted-foreground transition-all hover:border-primary/30 hover:bg-accent/60 hover:text-foreground hover:shadow-sm"
          >
            <span className="mt-0.5 text-base flex-none">{q.icon}</span>
            <span className="font-medium">{q.label}</span>
          </button>
        ))}
      </div>
    </div>
  );

  return (
    <section className="relative flex min-h-0 flex-1 flex-col overflow-hidden">
      <ThreadHeader
        title={title}
        onToggleSidebar={onToggleSidebar}
        onGoHome={onGoHome}
        hideSidebarToggleOnDesktop={hideSidebarToggleOnDesktop}
      />
      <ThreadViewport
        messages={messages}
        isStreaming={isStreaming}
        emptyState={emptyState}
        composer={
          <>
            {streamError ? (
              <StreamErrorNotice
                error={streamError}
                onDismiss={dismissStreamError}
              />
            ) : null}
            {session ? (
              <ThreadComposer
                onSend={send}
                disabled={!chatId}
                placeholder={
                  showHeroComposer
                    ? t("thread.composer.placeholderHero")
                    : t("thread.composer.placeholderThread")
                }
                modelLabel={toModelBadgeLabel(modelName)}
                variant={showHeroComposer ? "hero" : "thread"}
              />
            ) : (
              <ThreadComposer
                onSend={handleWelcomeSend}
                disabled={booting}
                placeholder={
                  booting
                    ? t("thread.composer.placeholderOpening")
                    : t("thread.composer.placeholderHero")
                }
                modelLabel={toModelBadgeLabel(modelName)}
                variant="hero"
              />
            )}
          </>
        }
      />
    </section>
  );
}

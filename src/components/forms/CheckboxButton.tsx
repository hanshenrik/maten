import React from "react";
import { Icon } from "../ui/Icon";
import { cn } from "../../utils/cn";
import { ui } from "../../utils/icons";

interface CheckboxButtonProps {
  checked: boolean;
  onChange?: () => void;
  /** When provided, only the checkbox area toggles; the rest of the card calls this instead */
  onCardClick?: () => void;
  label?: string;
  subLabel?: string;
  /** Detail aligned to the far right of the row, e.g. a shop name */
  endLabel?: string;
  className?: string;
}

/** A big tappable row with a check mark, for lists you tick off. */
export const CheckboxButton = ({
  checked,
  onChange,
  onCardClick,
  label,
  subLabel,
  endLabel,
  className,
}: CheckboxButtonProps) => {
  const checkboxCircle = (
    <div
      aria-hidden
      className={cn(
        "flex h-6 w-6 shrink-0 items-center justify-center rounded-full border-2 transition-colors",
        checked
          ? "border-primary bg-primary text-white"
          : "border-border bg-surface",
      )}
    >
      {checked && <Icon icon={ui.checked} className="h-4 w-4" />}
    </div>
  );

  const labelContent = (
    <div className="flex flex-col items-baseline">
      {label && (
        <span
          className={cn(
            "font-medium",
            checked ? "text-text-muted line-through" : "text-text",
          )}
        >
          {label}
        </span>
      )}
      {!checked && (
        <div className="flex items-center justify-between gap-2">
          {subLabel && (
            <span className="text-text-muted text-sm">{subLabel}</span>
          )}
          {subLabel && endLabel && <span className="text-text-muted">·</span>}
          {endLabel && (
            <span className="text-text-muted text-sm">{endLabel}</span>
          )}
        </div>
      )}
    </div>
  );

  const rowClasses = cn(
    "flex w-full items-center justify-between rounded-xl border p-4 text-left transition-all",
    checked
      ? "border-primary/20 bg-primary/10 opacity-60"
      : "border-border hover:border-text/20 bg-bg",
    className,
  );

  if (onCardClick) {
    return (
      <div className={cn(rowClasses, "cursor-pointer")} onClick={onCardClick}>
        <div className="flex items-center gap-3">
          <button
            type="button"
            role="checkbox"
            aria-checked={checked}
            onClick={(e) => {
              e.stopPropagation();
              onChange?.();
            }}
            className="shrink-0 cursor-pointer"
          >
            {checkboxCircle}
          </button>
          {labelContent}
        </div>
      </div>
    );
  }

  return (
    <button
      type="button"
      role="checkbox"
      aria-checked={checked}
      onClick={onChange}
      className={cn(rowClasses, "cursor-pointer")}
    >
      <div className="flex items-center gap-3">
        {checkboxCircle}
        {labelContent}
      </div>
    </button>
  );
};

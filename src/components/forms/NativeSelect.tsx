import React, { useId } from "react";
import { cn } from "../../utils/cn";
import { Icon } from "../ui/Icon";
import { ui } from "../../utils/icons";
import { Field, fieldClassName } from "./Field";

export interface NativeSelectOption {
  value: string;
  label: string;
}

interface NativeSelectProps {
  options: NativeSelectOption[];
  value: string;
  onChange: (value: string) => void;
  className?: string;
  label?: string;
  id?: string;
  ariaLabel?: string;
  /** Shown as a disabled placeholder option when nothing is selected */
  placeholder?: string;
  /** First option, which clears the selection. Omit to make the field required */
  emptyLabel?: string;
}

/** A plain HTML select styled like the other form controls. */
export const NativeSelect = ({
  options,
  value,
  onChange,
  className,
  label,
  id,
  ariaLabel,
  placeholder,
  emptyLabel,
}: NativeSelectProps) => {
  const generatedId = useId();
  const selectId = id ?? generatedId;

  const select = (
    <div className={cn("relative", className)}>
      <select
        id={selectId}
        aria-label={ariaLabel}
        value={value}
        onChange={(event) => onChange(event.target.value)}
        className={cn(
          fieldClassName,
          // 16px font: smaller text makes iOS Safari auto-zoom on focus
          "h-9 w-full cursor-pointer appearance-none py-1 pr-8 pl-2.5 text-base",
        )}
      >
        {placeholder && (
          <option value="" disabled>
            {placeholder}
          </option>
        )}
        {emptyLabel && <option value="">{emptyLabel}</option>}
        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>
      <div className="text-text-muted pointer-events-none absolute inset-y-0 right-0 flex w-8 items-center justify-center">
        <Icon icon={ui.chevronDown} className="h-3.5 w-3.5" />
      </div>
    </div>
  );

  if (label) {
    return (
      <Field htmlFor={selectId} label={label}>
        {select}
      </Field>
    );
  }

  return select;
};

import React from "react";
import { CATEGORIES } from "../data/categories";

type Selection = {
  value: string;
  scope: number;
  unit: string;
};

type Props = {
  onChange: (selection: Selection | null) => void;
};

export const CategorySelect: React.FC<Props> = ({ onChange }) => {
  const handleChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    const selected = e.target.value;

    if (!selected) {
      onChange(null);
      return;
    }

    for (const group of CATEGORIES) {
      const item = group.items.find((i) => i.value === selected);
      if (item) {
        onChange({
          value: item.value,
          scope: item.scope,
          unit: item.unit
        });
        return;
      }
    }
  };

  return (
    <div className="field">
      <label>Kategorija aktivnosti</label>
      <select onChange={handleChange} defaultValue="">
        <option value="">Odaberite kategoriju</option>
        {CATEGORIES.map((group) => (
          <optgroup key={group.group} label={group.group}>
            {group.items.map((item) => (
              <option key={item.value} value={item.value}>
                {item.label_hr}
              </option>
            ))}
          </optgroup>
        ))}
      </select>
    </div>
  );
};

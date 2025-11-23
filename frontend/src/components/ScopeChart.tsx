import React from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer,
} from "recharts";

type ScopeData = {
  scopeLabel: string;
  co2e: number;
};

type Props = {
  data: ScopeData[];
};

export const ScopeChart: React.FC<Props> = ({ data }) => {
  if (!data.length) {
    return null;
  }

  return (
    <div style={{ width: "100%", height: 300 }}>
      <h2>Emisije po scopeu</h2>
      <ResponsiveContainer>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="scopeLabel" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="co2e" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer
} from "recharts";

export default function AnalyticsChart({ reviews }) {

  if (!reviews || reviews.length === 0)
    return null;

  const positive = reviews.filter(
    r => r.sentiment === "POSITIVE"
  ).length;

  const negative = reviews.length - positive;

  const data = [

    {
      name: "Positive",
      value: positive
    },

    {
      name: "Negative",
      value: negative
    }

  ];

  const COLORS = [
    "#22c55e",
    "#ef4444"
  ];

  return (

    <div className="bg-white rounded-xl shadow-md p-6 mt-8">

      <h2 className="text-xl font-bold mb-4">

        Sentiment Analysis

      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <PieChart>

          <Pie
            data={data}
            dataKey="value"
            outerRadius={120}
            label
          >

            {data.map((entry, index) => (

              <Cell
                key={index}
                fill={COLORS[index]}
              />

            ))}

          </Pie>

          <Tooltip />

          <Legend />

        </PieChart>

      </ResponsiveContainer>

    </div>

  );

}
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer
} from "recharts";

export default function FakeReviewChart({ reviews }) {

  if (!reviews)
    return null;

  const fake = reviews.filter(
    r => r.is_fake
  ).length;

  const genuine = reviews.length - fake;

  const data = [

    {
      name: "Genuine",
      value: genuine
    },

    {
      name: "Fake",
      value: fake
    }

  ];

  return (

    <div className="bg-white rounded-xl shadow-md p-6">

      <h2 className="text-xl font-bold mb-4">

        Fake Review Detection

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

            <Cell fill="#2563eb" />

            <Cell fill="#dc2626" />

          </Pie>

          <Tooltip />

          <Legend />

        </PieChart>

      </ResponsiveContainer>

    </div>

  );

}
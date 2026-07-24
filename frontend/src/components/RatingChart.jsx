import {
  BarChart,
  XAxis,
  YAxis,
  Tooltip,
  Bar,
  ResponsiveContainer
} from "recharts";

export default function RatingChart({ reviews }) {

  if (!reviews)
    return null;

  const counts = {
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0
  };

  reviews.forEach(r => {
    counts[Math.round(r.rating)]++;
  });

  const data = [

    { star: "1★", count: counts[1] },
    { star: "2★", count: counts[2] },
    { star: "3★", count: counts[3] },
    { star: "4★", count: counts[4] },
    { star: "5★", count: counts[5] }

  ];

  return (

    <div className="bg-white rounded-xl shadow-md p-6">

      <h2 className="text-xl font-bold mb-4">

        Rating Distribution

      </h2>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <BarChart data={data}>

          <XAxis dataKey="star" />

          <YAxis />

          <Tooltip />

          <Bar
            dataKey="count"
            fill="#3b82f6"
          />

        </BarChart>

      </ResponsiveContainer>

    </div>

  );

}
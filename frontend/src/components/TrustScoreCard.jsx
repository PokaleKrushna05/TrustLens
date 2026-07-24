export default function TrustScoreCard({ score }) {

  if (score === undefined || score === null) return null;

  let color = "text-red-600";

  if (score >= 80) color = "text-green-600";
  else if (score >= 60) color = "text-yellow-600";

  return (

    <div className="bg-white rounded-xl shadow-md p-6">

      <h2 className="text-xl font-bold mb-4">
        Trust Score
      </h2>

      <div className={`text-6xl font-bold ${color}`}>
        {score}%
      </div>

      <p className="mt-3 text-gray-600">

        {score >= 80 && "Highly Trusted Product"}

        {score >= 60 && score < 80 && "Moderately Trusted"}

        {score < 60 && "Low Trust Product"}

      </p>

    </div>

  );

}
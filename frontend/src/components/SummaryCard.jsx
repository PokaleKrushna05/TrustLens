export default function SummaryCard({ summary }) {

  if (!summary) return null;

  return (

    <div className="bg-white rounded-xl shadow-md p-6 mt-6">

      <h2 className="text-xl font-bold mb-3">

        AI Review Summary

      </h2>

      <p className="text-gray-700 leading-8">

        {summary}

      </p>

    </div>

  );

}
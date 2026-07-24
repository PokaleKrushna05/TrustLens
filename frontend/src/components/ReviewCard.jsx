export default function ReviewCard({ review }) {

  return (

    <div className="bg-white rounded-xl shadow-md p-5 hover:shadow-xl transition">

      <div className="flex justify-between items-center">

        <div>

          <h3 className="font-bold text-lg">
            {review.reviewer}
          </h3>

          <p className="text-sm text-gray-500">
            {review.date}
          </p>

        </div>

        <div className="text-yellow-500 font-bold">

          ⭐ {review.rating}

        </div>

      </div>

      <h4 className="mt-4 font-semibold">

        {review.title}

      </h4>

      <p className="mt-2 text-gray-700">

        {review.review}

      </p>

      <div className="flex flex-wrap gap-3 mt-5">

        <span
          className={`px-3 py-1 rounded-full text-white text-sm ${
            review.sentiment === "POSITIVE"
              ? "bg-green-600"
              : "bg-red-600"
          }`}
        >
          {review.sentiment}
        </span>

        <span
          className={`px-3 py-1 rounded-full text-white text-sm ${
            review.is_fake
              ? "bg-red-700"
              : "bg-blue-600"
          }`}
        >
          {review.is_fake ? "Fake Review" : "Genuine"}
        </span>

        <span className="bg-gray-200 px-3 py-1 rounded-full text-sm">

          Confidence:
          {" "}
          {(review.confidence * 100).toFixed(1)}%

        </span>

      </div>

    </div>

  );

}
import ReviewCard from "./ReviewCard";

export default function ReviewList({ reviews }) {

  if (!reviews || reviews.length === 0)
    return null;

  return (

    <div className="mt-8">

      <h2 className="text-2xl font-bold mb-5">

        Customer Reviews

      </h2>

      <div className="grid md:grid-cols-2 gap-5">

        {reviews.map((review, index) => (

          <ReviewCard

            key={index}

            review={review}

          />

        ))}

      </div>

    </div>

  );

}
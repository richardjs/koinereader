import { e } from "./shortcuts.js";

import WordInfo from "./WordInfo.js";

export default function App() {
  const [loading, setLoading] = React.useState(true);
  const [words, setWords] = React.useState();
  const [wordn, setWordn] = React.useState(null);

  const searchParams = new URLSearchParams(window.location.search);
  const book = searchParams.get("book");

  React.useEffect(() => {
    fetch("/book/" + book + "/words")
      .then((response) => response.json())
      .then((json) => {
        setWords(json);
        setLoading(false);
      });
  }, []);

  if (loading) {
    return e("p", null, "Loading...");
  }

  function handleWordClick(event) {
    setWordn(event.target.dataset.n);
  }

  const word_spans = [];
  for (let i = 0; i < words.length; i++) {
    word_spans.push(
      e(
        "span",
        {
          className: "word" + (i == wordn ? " wordSelected" : " "),
          onClick: handleWordClick,
          key: i,
          "data-n": i,
        },
        words[i],
      ),
    );
    word_spans.push(" ");
  }

  return e(
    "div",
    null,
    e("p", { className: "text" }, word_spans),
    e(WordInfo, { book, wordn }),
  );
}

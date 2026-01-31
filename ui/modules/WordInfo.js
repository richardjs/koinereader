import { e } from "./shortcuts.js";

export default function WordInfo({ book, wordn }) {
  const [loading, setLoading] = React.useState(false);
  const [info, setInfo] = React.useState();

  React.useEffect(() => {
    if (!wordn) {
      return;
    }

    setLoading(true);
    fetch("/book/" + book + "/word/" + wordn)
      .then((response) => response.json())
      .then((json) => {
        console.log(json);
        setInfo(json);
        setLoading(false);

        document.querySelectorAll(".wordDetails").forEach((e) => {
          e.removeAttribute("open");
        });
      });
  }, [wordn]);

  if (!info) {
    return;
  }

  return e(
    "div",
    { className: "wordInfo" },
    info.word,
    info.lemma != info.normalized
      ? e(
          "details",
          { className: "wordDetails" },
          e("summary", null, "lemma"),
          info.lemma,
        )
      : null,
    info.parse
      ? e(
          "details",
          { className: "wordDetails" },
          e("summary", null, "parse"),
          info.parse,
        )
      : null,
  );
}

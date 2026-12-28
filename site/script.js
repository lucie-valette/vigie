// Au-delà de cette durée, on prévient que la mesure est ancienne.
const MAX_AGE_HOURS = 12;

const summary = document.querySelector("#summary");
const title = document.querySelector("#title");
const advice = document.querySelector("#advice");
const checked = document.querySelector("#checked");
const list = document.querySelector("#sites");

function showSummary(state, titleText, adviceText) {
  summary.dataset.state = state;
  title.textContent = titleText;
  advice.textContent = adviceText;
}

// Choisit le message principal selon les résultats.
function summarize(results) {
  const offline = results.filter((result) => !result.online);
  const noAnswerAtAll = results.every((result) => result.code === null);

  if (noAnswerAtAll) {
    // Tous les sites muets en même temps : Vigie a peut-être perdu sa connexion.
    showSummary("unknown", "Vigie n'a pas pu vérifier",
      "Aucun site n'a répondu. Le problème vient peut-être de Vigie.");
  } else if (offline.length === 0) {
    showSummary("online", "Tous les sites répondent",
      "Si l'un d'eux ne s'ouvre pas chez toi, essaie une autre connexion, comme la 4G.");
  } else {
    const names = offline.map((result) => result.site);
    const sentence = new Intl.ListFormat("fr").format(names);
    const verb = names.length === 1 ? "est en panne" : "sont en panne";
    showSummary("offline", `${sentence} ${verb}`,
      "Ce n'est pas juste chez toi.");
  }
}

// Affiche la date de la mesure, à l'heure de Paris.
function showDate(isoDate) {
  const date = new Date(isoDate);
  const text = date.toLocaleString("fr-FR", {
    timeZone: "Europe/Paris",
    weekday: "long",
    day: "numeric",
    month: "long",
    hour: "2-digit",
    minute: "2-digit",
  });
  checked.textContent = `Dernière vérification : ${text}.`;

  const ageInHours = (Date.now() - date) / (1000 * 60 * 60);
  if (ageInHours > MAX_AGE_HOURS) {
    checked.textContent += " Cette mesure est ancienne, la situation a pu changer.";
  }
}

function addText(parent, className, text) {
  const element = document.createElement("span");
  element.className = className;
  element.textContent = text;
  parent.append(element);
}

function statusText(result) {
  if (result.online) {
    return "En ligne";
  }
  return result.code === null ? "Pas de réponse" : "En panne";
}

function showSite(result) {
  const row = document.createElement("li");
  addText(row, "name", result.site);
  addText(row, result.online ? "status" : "status offline", statusText(result));
  addText(row, "time", result.time_ms === null ? "" : `${result.time_ms} ms`);
  list.append(row);
}

async function main() {
  try {
    // no-store : toujours demander le fichier le plus récent.
    const response = await fetch("results.json", { cache: "no-store" });
    if (!response.ok) {
      throw new Error(`Code HTTP ${response.status}`);
    }
    const results = await response.json();

    summarize(results);
    showDate(results[0].date);
    results.forEach(showSite);
  } catch (error) {
    console.error(error);
    showSummary("unknown", "Les résultats ne se chargent pas",
      "Recharge la page dans quelques minutes.");
  }
}

main();

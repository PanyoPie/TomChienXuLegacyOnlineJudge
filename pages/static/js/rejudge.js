try {
  const element = document.querySelector("button#btn-rejudge");
  element.addEventListener("click", () => {
    rejudge(parseInt(element.getAttribute("submission")));
  });
} catch (error) {}

function rejudge(id) {
  fetch(`/s/${id}/rejudge`, {
    method: "POST"
  }).then(res => {
    switch (res.status) {
      case 200:
        Swal.fire({
          title: "Request Success",
          text: `The submission whose ID is ${id} has been rejudged! Click OK to continue going to the submission view!`,
          icon: "success"
        }).then((result) => {
          window.location.href = `/s/${id}`;
        });
        break;
      case 403:
        Swal.fire({
          title: "Request Failed",
          text: `You don't have permission to perform this action!`,
          icon: "error"
        });
        break;
      case 404:
        Swal.fire({
          title: "Request Failed",
          text: `Can't find any submission whose ID is ${id}!`,
          icon: "error"
        });
        break;
      default:
        Swal.fire({
          title: "Request Failed",
          text: `Unexpected/Unidentified error. Can't execute this action!`,
          icon: "error"
        });
    }
  });
}
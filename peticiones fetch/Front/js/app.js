fetch("http://localhost:8080/api/v1/user")
    .then(response => response.json())
    .then(data => console.log(data))


function postUser(user) {
    fetch("http://localhost:8080/api/v1/user/insert", {
        method: "POST",
        body: JSON.stringify({
          userId: user.userId,
          username: user.username,
          email: user.email
        }),
        headers: {
          "Content-type": "application/json; charset=UTF-8",
        },
      })
      .then((json) => console.log(json));
}

function editUser(user, id) {
    fetch("http://localhost:8080/api/v1/user/edit/" + id, {
        method: "PUT",
        body: JSON.stringify({
          userId: id,
          username: user.username,
          email: user.email
        }),
        headers: {
          "Content-type": "application/json; charset=UTF-8",
        },
      })
      .then((json) => console.log(json));
}

function deleteUser(id) {
    fetch("http://localhost:8080/api/v1/user/delete/" + id, {
        method: "DELETE",
    }).then((json) => console.log(json));
}
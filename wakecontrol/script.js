const MAX_DAYS = 10;
const USERS_KEY = "wakecontrol_users_v1";
const SESSION_KEY = "wakecontrol_session_v1";
const DATA_KEY = "wakecontrol_data_v1";

const roleLabel = {
  keeper: "Кладовщик",
  staff: "Сотрудник",
  worker: "Работник",
};

const statusLabel = {
  stock: "На складе",
  issued: "Выдано",
  quarantine: "Карантин",
};

const defaultUsers = [
  { login: "keeper", password: "1234", name: "Смирнов", role: "keeper" },
  { login: "staff", password: "1234", name: "Иванов", role: "staff" },
  { login: "worker", password: "1234", name: "Козлов", role: "worker" },
];

const defaultData = () => ({
  devices: [
    { id: "NB-014", type: "Ноутбук", status: "stock", holder: null, daysLeft: null, issuedDays: null },
    { id: "NB-021", type: "Ноутбук", status: "issued", holder: "Иванов", daysLeft: 4, issuedDays: 6 },
    { id: "PR-003", type: "Проектор", status: "stock", holder: null, daysLeft: null, issuedDays: null },
    { id: "PR-008", type: "Проектор", status: "quarantine", holder: null, daysLeft: null, issuedDays: null },
    { id: "NB-033", type: "Ноутбук", status: "issued", holder: "Козлов", daysLeft: 1, issuedDays: 9 },
    { id: "TB-002", type: "Планшет", status: "stock", holder: null, daysLeft: null, issuedDays: null },
  ],
  requests: [{ id: 1, deviceId: "NB-014", staff: "Козлов", createdAt: "сегодня" }],
  log: [],
  nextRequestId: 2,
});

const state = {
  user: null,
  filter: "all",
  search: "",
  ...defaultData(),
};

const els = {
  authScreen: document.getElementById("auth-screen"),
  appShell: document.getElementById("app-shell"),
  loginForm: document.getElementById("login-form"),
  registerForm: document.getElementById("register-form"),
  authError: document.getElementById("auth-error"),
  userName: document.getElementById("user-name"),
  userRole: document.getElementById("user-role"),
  logoutBtn: document.getElementById("logout-btn"),
  introText: document.getElementById("intro-text"),
  stats: document.getElementById("stats"),
  rows: document.getElementById("device-rows"),
  deviceCount: document.getElementById("device-count"),
  requestCount: document.getElementById("request-count"),
  requests: document.getElementById("requests"),
  log: document.getElementById("log"),
  roleHint: document.getElementById("role-hint"),
  mineFilter: document.getElementById("mine-filter"),
  searchInput: document.getElementById("search-input"),
  toast: document.getElementById("toast"),
  modal: document.getElementById("modal"),
  modalTitle: document.getElementById("modal-title"),
  modalText: document.getElementById("modal-text"),
  modalBody: document.getElementById("modal-body"),
  modalActions: document.getElementById("modal-actions"),
};

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function loadUsers() {
  try {
    const raw = localStorage.getItem(USERS_KEY);
    if (!raw) {
      localStorage.setItem(USERS_KEY, JSON.stringify(defaultUsers));
      return [...defaultUsers];
    }
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [...defaultUsers];
  } catch {
    return [...defaultUsers];
  }
}

function saveUsers(users) {
  localStorage.setItem(USERS_KEY, JSON.stringify(users));
}

function normalizeDevice(device) {
  return {
    issuedDays: null,
    ...device,
  };
}

function loadData() {
  try {
    const raw = localStorage.getItem(DATA_KEY);
    if (!raw) return defaultData();
    const parsed = JSON.parse(raw);
    const base = defaultData();
    return {
      ...base,
      ...parsed,
      devices: Array.isArray(parsed.devices) ? parsed.devices.map(normalizeDevice) : base.devices,
      requests: Array.isArray(parsed.requests) ? parsed.requests : base.requests,
      log: Array.isArray(parsed.log) ? parsed.log : [],
      nextRequestId: parsed.nextRequestId || base.nextRequestId,
    };
  } catch {
    return defaultData();
  }
}

function saveData() {
  localStorage.setItem(
    DATA_KEY,
    JSON.stringify({
      devices: state.devices,
      requests: state.requests,
      log: state.log,
      nextRequestId: state.nextRequestId,
    })
  );
}

function setAuthError(message) {
  if (!message) {
    els.authError.hidden = true;
    els.authError.textContent = "";
    return;
  }
  els.authError.hidden = false;
  els.authError.textContent = message;
}

function canRequest(role) {
  return role === "staff" || role === "worker";
}

function isKeeper(role) {
  return role === "keeper";
}

function pushLog(text) {
  state.log.unshift({
    text,
    time: new Date().toLocaleTimeString("ru-RU", { hour: "2-digit", minute: "2-digit" }),
  });
  if (state.log.length > 16) state.log.pop();
  saveData();
}

function showToast(message, isError = false) {
  els.toast.hidden = false;
  els.toast.textContent = message;
  els.toast.classList.toggle("is-error", isError);
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => {
    els.toast.hidden = true;
  }, 2800);
}

function closeModal() {
  els.modal.hidden = true;
  els.modalActions.innerHTML = "";
  els.modalBody.innerHTML = "";
}

function openModal({ title, text, bodyHtml = "", actions }) {
  els.modal.hidden = false;
  els.modalTitle.textContent = title;
  els.modalText.textContent = text;
  els.modalBody.innerHTML = bodyHtml;
  els.modalActions.innerHTML = "";
  actions.forEach((action) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = `btn ${action.className || "btn-ghost"}`;
    btn.textContent = action.label;
    btn.addEventListener("click", () => {
      action.onClick?.();
      if (!action.keepOpen) closeModal();
    });
    els.modalActions.appendChild(btn);
  });
}

function getDevice(id) {
  return state.devices.find((d) => d.id === id);
}

function borrowers() {
  return loadUsers().filter((u) => canRequest(u.role));
}

function showApp() {
  document.body.classList.remove("is-guest");
  document.body.classList.add("is-authed");
  els.authScreen.hidden = true;
  els.appShell.hidden = false;
  els.userName.textContent = state.user.name;
  els.userRole.textContent = roleLabel[state.user.role];
  els.mineFilter.hidden = !canRequest(state.user.role);
  if (state.filter === "mine" && !canRequest(state.user.role)) {
    state.filter = "all";
    document.querySelectorAll(".chip").forEach((c) => {
      c.classList.toggle("is-active", c.dataset.filter === "all");
    });
  }
  window.scrollTo(0, 0);
  render();
}

function showAuth() {
  document.body.classList.remove("is-authed");
  document.body.classList.add("is-guest");
  els.authScreen.hidden = false;
  els.appShell.hidden = true;
  state.user = null;
  localStorage.removeItem(SESSION_KEY);
}

function login(loginValue, password) {
  const users = loadUsers();
  const cleanLogin = String(loginValue || "").trim().toLowerCase();
  const user = users.find(
    (u) => u.login.toLowerCase() === cleanLogin && u.password === String(password || "")
  );
  if (!user) {
    setAuthError("Неверный логин или пароль");
    return false;
  }

  state.user = { login: user.login, name: user.name, role: user.role };
  localStorage.setItem(SESSION_KEY, JSON.stringify(state.user));
  setAuthError("");
  pushLog(`${user.name} вошёл как ${roleLabel[user.role]}`);
  showApp();
  showToast(`Добро пожаловать, ${user.name}`);
  return true;
}

function register({ name, login, password, role }) {
  const users = loadUsers();
  const cleanLogin = String(login || "").trim().toLowerCase();
  const cleanName = String(name || "").trim();
  const cleanPassword = String(password || "");
  const cleanRole = String(role || "");

  if (!cleanName) {
    setAuthError("Укажите имя");
    return false;
  }
  if (!/^[a-z0-9._-]{3,}$/i.test(cleanLogin)) {
    setAuthError("Логин: минимум 3 символа, латиница/цифры");
    return false;
  }
  if (users.some((u) => u.login.toLowerCase() === cleanLogin)) {
    setAuthError("Такой логин уже занят");
    return false;
  }
  if (cleanPassword.length < 4) {
    setAuthError("Пароль слишком короткий");
    return false;
  }
  if (!roleLabel[cleanRole]) {
    setAuthError("Выберите роль");
    return false;
  }

  users.push({
    login: cleanLogin,
    password: cleanPassword,
    name: cleanName,
    role: cleanRole,
  });
  saveUsers(users);
  setAuthError("");
  return login(cleanLogin, cleanPassword);
}

function countByStatus(status) {
  return state.devices.filter((d) => d.status === status).length;
}

function renderStats() {
  els.stats.innerHTML = `
    <article class="stat"><strong>${state.devices.length}</strong><span>устройств</span></article>
    <article class="stat"><strong>${countByStatus("stock")}</strong><span>на складе</span></article>
    <article class="stat"><strong>${countByStatus("issued")}</strong><span>выдано</span></article>
    <article class="stat"><strong>${countByStatus("quarantine")}</strong><span>в карантине</span></article>
  `;
}

function renderRoleHint() {
  const map = {
    keeper: "Вы кладовщик: подтверждаете выдачу, возврат, продление и карантин.",
    staff: "Вы сотрудник: оставляете заявки и можете отменить свои заявки.",
    worker: "Вы работник: берёте технику через заявку и смотрите раздел «Мои».",
  };
  els.roleHint.textContent = map[state.user.role];
  els.introText.textContent =
    state.user.role === "keeper"
      ? "Обрабатывайте заявки и ведите статусы устройств по серийному номеру."
      : "Оставляйте заявки на свободную технику. Выдачу подтверждает кладовщик.";
}

function filteredDevices() {
  const q = state.search.trim().toLowerCase();
  let list = state.devices;

  if (state.filter === "mine") {
    list = list.filter((d) => d.holder === state.user.name);
  } else if (state.filter !== "all") {
    list = list.filter((d) => d.status === state.filter);
  }

  if (q) {
    list = list.filter((d) => {
      const hay = `${d.id} ${d.type} ${d.holder || ""} ${statusLabel[d.status]}`.toLowerCase();
      return hay.includes(q);
    });
  }

  return list;
}

function makeBtn(label, className, onClick, disabled = false) {
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = `btn ${className}`;
  btn.textContent = label;
  btn.disabled = disabled;
  btn.addEventListener("click", onClick);
  return btn;
}

function buildActions(device) {
  const buttons = [];
  const role = state.user.role;

  if (canRequest(role)) {
    const alreadyRequested = state.requests.some(
      (r) => r.deviceId === device.id && r.staff === state.user.name
    );
    buttons.push(
      makeBtn(
        alreadyRequested ? "Заявка есть" : "Заявка",
        "btn-primary",
        () => createRequest(device.id),
        device.status !== "stock" || alreadyRequested
      )
    );
    return buttons;
  }

  if (device.status === "stock") {
    buttons.push(makeBtn("Выдать", "btn-primary", () => issueDevice(device.id)));
  }
  if (device.status === "issued") {
    buttons.push(makeBtn("Продлить", "btn-ghost", () => extendDevice(device.id)));
    buttons.push(makeBtn("Вернуть ОК", "btn-ghost", () => returnDevice(device.id, false)));
    buttons.push(makeBtn("Повреждено", "btn-danger", () => returnDevice(device.id, true)));
  }
  if (device.status === "quarantine") {
    buttons.push(makeBtn("С осмотра", "btn-primary", () => releaseQuarantine(device.id)));
  }
  return buttons;
}

function renderDevices() {
  const list = filteredDevices();
  els.deviceCount.textContent = `${list.length} в списке`;
  els.rows.innerHTML = "";

  if (!list.length) {
    els.rows.innerHTML = `
      <tr>
        <td colspan="6" class="empty-row">Ничего не найдено по текущему фильтру</td>
      </tr>
    `;
    return;
  }

  list.forEach((device) => {
    const tr = document.createElement("tr");
    const days =
      device.status === "issued" && device.daysLeft != null ? `${device.daysLeft} дн.` : "—";

    tr.innerHTML = `
      <td class="serial">${escapeHtml(device.id)}</td>
      <td>${escapeHtml(device.type)}</td>
      <td><span class="badge ${device.status}">${statusLabel[device.status]}</span></td>
      <td>${escapeHtml(device.holder || "—")}</td>
      <td>${days}</td>
      <td><div class="actions"></div></td>
    `;
    const actions = tr.querySelector(".actions");
    buildActions(device).forEach((btn) => actions.appendChild(btn));
    els.rows.appendChild(tr);
  });
}

function createRequest(deviceId) {
  const device = getDevice(deviceId);
  if (!device || device.status !== "stock") {
    return showToast("Устройство недоступно для заявки", true);
  }
  if (state.requests.some((r) => r.deviceId === deviceId)) {
    return showToast("Заявка на это устройство уже есть", true);
  }
  if (state.devices.some((d) => d.status === "issued" && d.holder === state.user.name)) {
    return showToast("Сначала верните текущее устройство", true);
  }

  state.requests.unshift({
    id: state.nextRequestId++,
    deviceId,
    staff: state.user.name,
    createdAt: "сейчас",
  });
  pushLog(`Заявка на ${deviceId} от ${state.user.name}`);
  showToast(`Заявка на ${deviceId} создана`);
  render();
}

function cancelRequest(requestId) {
  const req = state.requests.find((r) => r.id === requestId);
  if (!req) return;
  if (!isKeeper(state.user.role) && req.staff !== state.user.name) {
    return showToast("Можно отменить только свою заявку", true);
  }
  state.requests = state.requests.filter((r) => r.id !== requestId);
  pushLog(`Заявка на ${req.deviceId} отменена (${state.user.name})`);
  showToast("Заявка отменена");
  render();
}

function issueDevice(deviceId) {
  const device = getDevice(deviceId);
  if (!device) return;

  if (device.status === "quarantine") {
    return showToast("Заблокировано до завершения осмотра", true);
  }
  if (device.status === "issued") {
    return showToast("Ожидайте возврата — устройство уже выдано", true);
  }
  if (device.status !== "stock") {
    return showToast("Выдавать можно только исправное со склада", true);
  }

  const request = state.requests.find((r) => r.deviceId === deviceId);
  const people = borrowers();
  if (!people.length) {
    return showToast("Нет зарегистрированных сотрудников/работников", true);
  }

  const options = people
    .map((u) => {
      const selected = request && request.staff === u.name ? "selected" : "";
      return `<option value="${escapeHtml(u.name)}" ${selected}>${escapeHtml(u.name)} (${roleLabel[u.role]})</option>`;
    })
    .join("");

  openModal({
    title: `Выдача ${deviceId}`,
    text: "Выберите сотрудника или работника и подтвердите выдачу.",
    bodyHtml: `
      <label>
        Кому выдать
        <select id="issue-holder">${options}</select>
      </label>
    `,
    actions: [
      {
        label: "Подтвердить",
        className: "btn-primary",
        keepOpen: true,
        onClick: () => {
          const select = document.getElementById("issue-holder");
          const holder = select?.value || request?.staff;
          if (!holder) {
            showToast("Выберите получателя", true);
            return;
          }
          if (state.devices.some((d) => d.status === "issued" && d.holder === holder)) {
            showToast(`${holder} уже держит другое устройство`, true);
            return;
          }
          device.status = "issued";
          device.holder = holder;
          device.daysLeft = MAX_DAYS;
          device.issuedDays = 0;
          state.requests = state.requests.filter((r) => r.deviceId !== deviceId);
          pushLog(`Выдано ${deviceId} → ${holder} (${state.user.name})`);
          showToast(`${deviceId} выдано: ${holder}`);
          closeModal();
          render();
        },
      },
      { label: "Отмена", className: "btn-ghost" },
    ],
  });
}

function extendDevice(deviceId) {
  const device = getDevice(deviceId);
  if (!device || device.status !== "issued") return;

  const spent = device.issuedDays ?? Math.max(0, MAX_DAYS - (device.daysLeft ?? 0));
  const left = device.daysLeft ?? 0;
  const add = Math.min(3, MAX_DAYS - spent - left);

  if (add <= 0) {
    return showToast("Лимит исчерпан, верните устройство на склад", true);
  }

  device.issuedDays = spent;
  device.daysLeft = left + add;
  pushLog(`Продление ${deviceId} на ${add} дн.`);
  showToast(`${deviceId}: срок продлён на ${add} дн.`);
  saveData();
  render();
}

function returnDevice(deviceId, damaged) {
  const device = getDevice(deviceId);
  if (!device || device.status !== "issued") return;

  openModal({
    title: damaged ? "Возврат с повреждением" : `Возврат ${deviceId}`,
    text: damaged
      ? "Устройство уйдёт в карантин и не будет выдаваться до осмотра."
      : "Устройство вернётся на склад как исправное.",
    actions: [
      {
        label: damaged ? "В карантин" : "На склад",
        className: damaged ? "btn-danger" : "btn-primary",
        onClick: () => {
          device.status = damaged ? "quarantine" : "stock";
          device.holder = null;
          device.daysLeft = null;
          device.issuedDays = null;
          pushLog(
            damaged
              ? `${deviceId} возвращён в карантин`
              : `${deviceId} возвращён на склад`
          );
          showToast(damaged ? `${deviceId} в карантине` : `${deviceId} на складе`);
          render();
        },
      },
      { label: "Отмена", className: "btn-ghost" },
    ],
  });
}

function releaseQuarantine(deviceId) {
  const device = getDevice(deviceId);
  if (!device || device.status !== "quarantine") return;
  device.status = "stock";
  pushLog(`${deviceId} снят с карантина`);
  showToast(`${deviceId} снова на складе`);
  saveData();
  render();
}

function visibleRequests() {
  if (isKeeper(state.user.role) || state.user.role === "staff") {
    return state.requests;
  }
  // worker sees only own requests
  return state.requests.filter((r) => r.staff === state.user.name);
}

function renderRequests() {
  const list = visibleRequests();
  els.requestCount.textContent = `${list.length}`;
  if (!list.length) {
    els.requests.innerHTML = `<p class="empty">Активных заявок нет</p>`;
    return;
  }

  els.requests.innerHTML = "";
  list.forEach((req) => {
    const device = getDevice(req.deviceId);
    const div = document.createElement("div");
    div.className = "request";
    div.innerHTML = `
      <strong>${escapeHtml(req.deviceId)}</strong>
      <p>${escapeHtml(req.staff)} · ${escapeHtml(req.createdAt)}${device ? ` · ${statusLabel[device.status]}` : ""}</p>
      <div class="request-actions"></div>
    `;
    const actions = div.querySelector(".request-actions");
    if (isKeeper(state.user.role)) {
      actions.appendChild(
        makeBtn("Выдать", "btn-primary", () => issueDevice(req.deviceId), device?.status !== "stock")
      );
      actions.appendChild(makeBtn("Отклонить", "btn-ghost", () => cancelRequest(req.id)));
    } else if (req.staff === state.user.name) {
      actions.appendChild(makeBtn("Отменить", "btn-ghost", () => cancelRequest(req.id)));
    } else {
      actions.innerHTML = `<span class="empty" style="padding:0">Ожидает кладовщика</span>`;
    }
    els.requests.appendChild(div);
  });
}

function renderLog() {
  if (!state.log.length) {
    els.log.innerHTML = `<li class="empty">Пока пусто — выполните действие</li>`;
    return;
  }
  els.log.innerHTML = state.log
    .map((item) => `<li><strong>${escapeHtml(item.time)}</strong>${escapeHtml(item.text)}</li>`)
    .join("");
}

function render() {
  if (!state.user) return;
  renderRoleHint();
  renderStats();
  renderDevices();
  renderRequests();
  renderLog();
  saveData();
}

document.querySelectorAll(".auth-tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    document.querySelectorAll(".auth-tab").forEach((t) => t.classList.toggle("is-active", t === tab));
    const isLogin = tab.dataset.tab === "login";
    els.loginForm.hidden = !isLogin;
    els.registerForm.hidden = isLogin;
    setAuthError("");
  });
});

els.loginForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(els.loginForm);
  login(String(data.get("login") || ""), String(data.get("password") || ""));
});

els.registerForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(els.registerForm);
  register({
    name: String(data.get("name") || ""),
    login: String(data.get("login") || ""),
    password: String(data.get("password") || ""),
    role: String(data.get("role") || ""),
  });
});

els.logoutBtn.addEventListener("click", () => {
  const name = state.user?.name || "Пользователь";
  pushLog(`${name} вышел из системы`);
  showAuth();
  showToast("Вы вышли из аккаунта");
});

document.querySelectorAll(".chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    state.filter = chip.dataset.filter;
    document.querySelectorAll(".chip").forEach((c) => c.classList.toggle("is-active", c === chip));
    renderDevices();
  });
});

if (els.searchInput) {
  els.searchInput.addEventListener("input", () => {
    state.search = els.searchInput.value;
    renderDevices();
  });
}

els.modal.addEventListener("click", (event) => {
  if (event.target === els.modal) closeModal();
});

document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && !els.modal.hidden) closeModal();
});

(function init() {
  document.body.classList.add("is-guest");

  const data = loadData();
  state.devices = data.devices.map(normalizeDevice);
  state.requests = data.requests;
  state.log = data.log || [];
  state.nextRequestId = data.nextRequestId || 2;
  loadUsers();

  // One-time repair for old seed holders that broke "Мои"
  const brokenHolders = new Set(["Петров", "Сидорова"]);
  let repaired = false;
  state.devices.forEach((d) => {
    if (d.holder && brokenHolders.has(d.holder)) {
      d.holder = d.id === "NB-033" ? "Козлов" : "Иванов";
      repaired = true;
    }
    if (d.status === "issued" && d.issuedDays == null && d.daysLeft != null) {
      d.issuedDays = Math.max(0, MAX_DAYS - d.daysLeft);
      repaired = true;
    }
  });
  if (repaired) saveData();

  try {
    const session = JSON.parse(localStorage.getItem(SESSION_KEY) || "null");
    if (session?.login && session?.role && roleLabel[session.role]) {
      const users = loadUsers();
      const exists = users.some((u) => u.login === session.login && u.role === session.role);
      if (exists) {
        state.user = session;
        showApp();
        return;
      }
    }
  } catch {
    /* ignore */
  }
  showAuth();
})();

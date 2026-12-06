import { createHandlers } from "../server/handlers.js";
import { nodeAdapter } from "../server/node.js";

// Stripe signe le corps exact de la requête : il doit rester brut.
export const config = { api: { bodyParser: false } };
export default nodeAdapter(createHandlers().webhook);

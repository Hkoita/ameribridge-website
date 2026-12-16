import { createHandlers } from "../server/handlers.js";
import { nodeAdapter } from "../server/node.js";

export const config = { api: { bodyParser: false } };
export default nodeAdapter(createHandlers().upload);

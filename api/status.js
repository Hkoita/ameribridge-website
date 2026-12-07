import { createHandlers } from "../server/handlers.js";
import { nodeAdapter } from "../server/node.js";

export default nodeAdapter(createHandlers().status);

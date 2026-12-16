// Coffre privé des documents de candidature (Vercel Blob, accès privé, région iad1).
// Le navigateur y dépose chaque PDF avec une adresse signée de courte durée ; rien n'y est public.
// Tout s'efface seul au bout de VAULT_DAYS jours : un dossier payé est déjà parti à l'équipe par e-mail.

/** 45 jours : la page de paiement (24 h) puis le lien de reprise de Stripe (30 jours), avec de la marge. */
export const VAULT_DAYS = 45;
export const VAULT_FILE_MAX = 10 * 1024 * 1024;
export const VAULT_ID = /^[a-f0-9]{32}$/;
export const vaultPath = (id, name) => `candidatures/${id}/${name}`;
const PDF = "application/pdf";

/** Le coffre réel, ou null tant qu'il n'est pas relié au projet (BLOB_STORE_ID). */
export function blobVault(env = process.env, load = () => import("@vercel/blob")) {
  const storeId = String(env.BLOB_STORE_ID || "").trim().replace(/^store_/, "");
  if (!storeId) return null;
  const keep = { addRandomSuffix: false, allowOverwrite: true, ttlDays: VAULT_DAYS };
  return {
    /** Adresse de dépôt d'un PDF, valable 30 minutes, limitée à ce seul fichier. */
    async uploadTarget(pathname) {
      const { issueSignedToken, presignUrl } = await load();
      const rules = { allowedContentTypes: [PDF], maximumSizeInBytes: VAULT_FILE_MAX, validUntil: Date.now() + 30 * 60 * 1000 };
      const token = await issueSignedToken({ pathname, operations: ["put"], ...rules });
      const { presignedUrl } = await presignUrl(token, { operation: "put", pathname, access: "private", ...rules, ...keep });
      // Les en-têtes qu'envoie la bibliothèque officielle (version 13 de l'API).
      return { url: presignedUrl, headers: { "x-api-version": "13", "x-vercel-blob-store-id": storeId, "x-vercel-blob-access": "private", "x-content-type": PDF } };
    },
    async write(pathname, body, contentType) {
      const { put } = await load();
      await put(pathname, body, { access: "private", contentType, ...keep });
    },
    /** Les octets d'un fichier, ou null s'il n'existe pas (ou plus). */
    async read(pathname) {
      const { get } = await load();
      const found = await get(pathname, { access: "private", useCache: false });
      if (!found?.stream) return null;
      return new Uint8Array(await new Response(found.stream).arrayBuffer());
    },
  };
}

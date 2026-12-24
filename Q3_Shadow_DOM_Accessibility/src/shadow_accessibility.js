
function inspectAccessibilityTree(root) {
    const results = [];

    function visit(node, depth = 0) {
        if (!node || depth > 30) return;

        const role = node.getAttribute?.("role");
        const ariaLabel = node.getAttribute?.("aria-label");
        const ariaLive = node.getAttribute?.("aria-live");

        if (role || ariaLabel || ariaLive) {
            results.push({
                role: role || "unknown",
                accessibleName: ariaLabel || "",
                liveRegion: ariaLive || "off",
                depth
            });
        }

        if (node.shadowRoot) {
            visit(node.shadowRoot, depth + 1);
        }

        for (const child of node.children || []) {
            visit(child, depth + 1);
        }
    }

    visit(root);
    return results;
}

function rankAccessibleTargets(nodes, expectedRole) {
    return nodes
        .filter(node => node.role === expectedRole)
        .sort((a, b) => a.depth - b.depth);
}

if (typeof module !== "undefined") {
    module.exports = {
        inspectAccessibilityTree,
        rankAccessibleTargets
    };
}

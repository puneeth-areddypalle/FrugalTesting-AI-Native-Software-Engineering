
# Q3 - Sealed Shadow DOM Accessibility

## Objective

Design a resilient automation strategy for deeply nested Shadow DOM interfaces with dynamic and obfuscated selectors.

## Approach

The solution uses semantic accessibility information instead of fragile CSS selectors or generated element IDs.

## Strategy

- Inspect accessible roles and properties.
- Use accessibility tree relationships.
- Avoid absolute XPath and text-based selectors.
- Respect closed Shadow DOM boundaries.
- Validate control state before and after interaction.
- Stop when a target cannot be identified confidently.

## Limitations

The JavaScript helper can inspect only DOM nodes and open shadow roots exposed to page scripts. Closed Shadow DOM requires supported browser or operating-system accessibility interfaces.

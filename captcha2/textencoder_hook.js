(function() { // 使用一个立即执行函数表达式 (IIFE) 来避免污染全局作用域

    console.log("[TextEncoder Hook] Initializing...");

    if (typeof TextEncoder === 'undefined') {
        console.warn("[TextEncoder Hook] TextEncoder is not defined in this environment. Hook skipped.");
        return;
    }

    const OriginalTextEncoder = TextEncoder;

    window.TextEncoder = function() { // 或 globalThis.TextEncoder
        console.log("[TextEncoder Hook] New TextEncoder instance requested.");

        const originalInstance = new OriginalTextEncoder();

        originalInstance.encode = function(inputString) {
            console.log("[TextEncoder Hook] --- Instance Encode Call ---");
            console.log("[TextEncoder Hook] Original input string:", inputString);
            console.log("[TextEncoder Hook] Input type:", typeof inputString);

            // *** 在这里添加 debugger 语句，当 encode 方法被调用时暂停执行 ***
            debugger;

            const encodedResult = OriginalTextEncoder.prototype.encode.call(originalInstance, inputString);

            console.log("[TextEncoder Hook] Encoded Uint8Array result:", encodedResult);
            console.log("[TextEncoder Hook] Encoded result (hex):", Array.from(encodedResult).map(b => b.toString(16).padStart(2, '0')).join(' '));

            // 你可以在这里修改 inputString 或 encodedResult
            // 例如：
            // if (inputString === "sensitive_data") {
            //     console.log("[TextEncoder Hook] Modifying sensitive_data output!");
            //     return new OriginalTextEncoder().encode("modified_data");
            // }

            console.log("[TextEncoder Hook] --- End Instance Encode Call ---");
            return encodedResult;
        };

        return originalInstance;
    };

    // (可选) Hook TextEncoder.prototype.encode 方法，也加入 debugger
    if (typeof OriginalTextEncoder.prototype.encode !== 'undefined') {
        const OriginalPrototypeEncode = OriginalTextEncoder.prototype.encode;
        OriginalTextEncoder.prototype.encode = function(inputString) {
            console.log("[TextEncoder Hook] --- Prototype Encode Call ---");
            console.log("[TextEncoder Hook] Original input string (prototype call):", inputString);

            // *** 在这里添加 debugger 语句，当 prototype encode 方法被调用时暂停执行 ***
            debugger;

            const encodedResult = OriginalPrototypeEncode.call(this, inputString);

            console.log("[TextEncoder Hook] Encoded Uint8Array result (prototype call):", encodedResult);
            console.log("[TextEncoder Hook] Encoded result (hex, prototype call):", Array.from(encodedResult).map(b => b.toString(16).padStart(2, '0')).join(' '));

            console.log("[TextEncoder Hook] --- End Prototype Encode Call ---");
            return encodedResult;
        };
    }

    console.log("[TextEncoder Hook] Applied successfully! When `encode` is called, debugger will activate.");

})();
function checkIfInstanceOf(obj: any, classFunction: any): boolean {
      if (obj === null || obj === undefined || typeof classFunction !== "function")
        return false;

    let curr = Object.getPrototypeOf(obj);

    while (curr !== null) {
        if (curr === (classFunction as Function).prototype)
        return true;
        curr = Object.getPrototypeOf(curr);
    }

    return false;
};

/**
 * checkIfInstanceOf(new Date(), Date); // true
 */
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

contract Math {

    function add(uint256 x, uint256 y) public pure returns (uint256) {
        return x + y;
    }

    function divide(uint256 x, uint256 y) public pure returns (uint256) {
        return x / y;
    }

    function average(uint256 x, uint256 y) external pure returns (uint256) {
        unchecked {
            return (x + y) / 2;
        }
    }

    function flawedCeilDiv(uint256 n, uint256 d) external pure returns (uint256 z) {
        assembly { 
            z := div(sub(add(n, d), 1), d) 
        }
    }

    function unsafeDivUp(uint256 x, uint256 y) external pure returns (uint256 z) {
        /// @solidity memory-safe-assembly
        assembly {
            // Add 1 to x * y if x % y > 0. Note this will
            // return 0 instead of reverting if y is zero.
            z := add(gt(mod(x, y), 0), div(x, y))
        }
    }

    function max(uint256 x, uint256 y) external pure returns (uint256 z) {
    assembly {
        z := xor(x, mul(xor(x, y), gt(y, x)))
    }
}

}

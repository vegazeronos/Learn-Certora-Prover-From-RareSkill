// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import {Math} from "src/MathExample.sol";
import {Test} from "forge-std/Test.sol";

contract TestMath is Test {
    Math math = new Math();
    function setUp() public{

    }

    function test_mathEquationIsRight() public{
        assert(math.eqn(2, 6) == true);
    }
}
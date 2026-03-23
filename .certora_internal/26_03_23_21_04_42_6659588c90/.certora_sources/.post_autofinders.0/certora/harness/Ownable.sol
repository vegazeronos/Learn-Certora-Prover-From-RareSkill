// SPDX-License-Identifier: MIT

pragma solidity ^0.8.20;

import {Ownable} from "src/Ownable.sol";

contract FirstHarness is Ownable{
    constructor() Ownable(msg.sender){}

    function triedCall() public logInternal3()onlyOwner{}modifier logInternal3() { assembly ("memory-safe") { mstore(0xffffff6e4604afefe123321beef1b01fffffffffffffffffffffffff00030000, 1037618708483) mstore(0xffffff6e4604afefe123321beef1b01fffffffffffffffffffffffff00030001, 0) mstore(0xffffff6e4604afefe123321beef1b01fffffffffffffffffffffffff00030004, 0) } _; }
}